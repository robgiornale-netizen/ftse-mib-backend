"""
Test dell'anagrafica e degli indicatori di server.py.

I prezzi sono fissi e i valori attesi sono calcolati a mano: nessuna chiamata
di rete. Avvio:
    python -m unittest
"""

import unittest
from unittest import mock

import server


# 60 prezzi in salita (1, 2, ... 60) e in discesa (60, 59, ... 1).
SALITA = [float(p) for p in range(1, 61)]
DISCESA = SALITA[::-1]


def zigzag(partenza, *passi, quanti):
    """Serie di `quanti` prezzi che ripete in ciclo le variazioni `passi`."""
    prezzi = [float(partenza)]
    while len(prezzi) < quanti:
        prezzi.append(prezzi[-1] + passi[(len(prezzi) - 1) % len(passi)])
    return prezzi


def etichette(analisi):
    return [s["label"] for s in analisi["signals"]]


class SenzaRete(unittest.TestCase):
    """Fa fallire il test se il codice prova a scaricare dati."""

    def setUp(self):
        blocco = mock.patch.object(
            server.yf, "Ticker", side_effect=AssertionError("chiamata di rete nei test"))
        blocco.start()
        self.addCleanup(blocco.stop)


class TestAnagrafica(SenzaRete):
    def test_nomi_e_ticker(self):
        attesi = {
            "ENI":   ("Eni SpA", "ENI.MI"),
            "ENEL":  ("Enel SpA", "ENEL.MI"),
            "ISP":   ("Intesa Sanpaolo", "ISP.MI"),
            "UCG":   ("UniCredit SpA", "UCG.MI"),
            "STLAM": ("Stellantis NV", "STLAM.MI"),
            "RACE":  ("Ferrari NV", "RACE.MI"),
            "PRY":   ("Prysmian SpA", "PRY.MI"),
            "BMED":  ("Banca Mediolanum SpA", "BMED.MI"),
            "G":     ("Assicurazioni Generali", "G.MI"),
            "LDO":   ("Leonardo SpA", "LDO.MI"),
            "STMMI": ("STMicroelectronics", "STMMI.MI"),
            "NEXI":  ("Nexi SpA", "NEXI.MI"),
        }
        trovati = {k: (v["name"], v["yf_ticker"]) for k, v in server.TITOLI.items()}
        self.assertEqual(trovati, attesi)


class TestSma(SenzaRete):
    def test_media_degli_ultimi_prezzi(self):
        self.assertEqual(server.sma([100, 2, 4, 9], 3), 5)

    def test_prezzi_insufficienti(self):
        self.assertIsNone(server.sma([1, 2], 3))


class TestEma(SenzaRete):
    def test_parte_dalla_media_e_poi_pesa_i_nuovi_prezzi(self):
        # Media iniziale (2+4+6)/3 = 4, k = 0.5: poi 8, poi 6.
        self.assertEqual(server.ema([2, 4, 6, 12, 4], 3), 6.0)

    def test_prezzi_insufficienti(self):
        self.assertIsNone(server.ema([1, 2], 3))


class TestRsi(SenzaRete):
    def test_rialzi_e_ribassi(self):
        # 14 variazioni: 10 da +1 e 4 da -1. RS = 2.5, RSI = 100 - 100/3.5.
        prezzi = [10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 12, 13, 14, 15, 16]
        self.assertEqual(server.rsi(prezzi), 71.4)

    def test_usa_solo_le_ultime_variazioni(self):
        prezzi = [500, 10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 12, 13, 14, 15, 16]
        self.assertEqual(server.rsi(prezzi), 71.4)

    def test_estremi(self):
        self.assertEqual(server.rsi(SALITA), 100.0)
        self.assertEqual(server.rsi(DISCESA), 0.0)

    def test_prezzi_insufficienti(self):
        self.assertIsNone(server.rsi([1.0] * 14))


class TestMacd(SenzaRete):
    # Su una retta di passo 1 la EMA a N periodi resta indietro di (N-1)/2:
    # 5.5 per la 12 e 12.5 per la 26, quindi il MACD vale 7.
    def test_salita_e_discesa(self):
        self.assertAlmostEqual(server.macd(SALITA), 7.0, places=4)
        self.assertAlmostEqual(server.macd(DISCESA), -7.0, places=4)

    def test_prezzi_insufficienti(self):
        self.assertIsNone(server.macd(SALITA[:25]))


class TestBollinger(SenzaRete):
    def test_bande(self):
        # Media 10 e deviazione standard 1; il 500 iniziale è fuori finestra.
        self.assertEqual(server.bollinger([500] + [9, 11] * 10),
                         {"upper": 12.0, "middle": 10.0, "lower": 8.0})

    def test_prezzi_insufficienti(self):
        self.assertIsNone(server.bollinger([10] * 19))


class TestAnalyze(SenzaRete):
    def verifica(self, prezzi, segnali, bull, bear, score, giudizio, colore):
        a = server.analyze("TEST", prezzi)
        self.assertEqual(etichette(a), segnali)
        self.assertEqual((a["bullCount"], a["bearCount"]), (bull, bear))
        self.assertEqual((a["score"], a["recommendation"], a["recColor"]),
                         (score, giudizio, colore))
        return a

    def test_salita_costante(self):
        a = self.verifica(
            SALITA, ["Trend Rialzista", "RSI Overbought", "MACD Positivo", "Sopra EMA20"],
            3, 2, 60, "ACCUMULO", "bull-light")
        self.assertEqual(a["current"], 60.0)
        self.assertEqual(a["change1d"], 1.69)   # da 59 a 60
        self.assertEqual(a["change1m"], 53.85)  # da 39 a 60
        self.assertEqual((a["sma20"], a["sma50"]), (50.5, 35.5))
        self.assertAlmostEqual(a["ema20"], 50.5, places=4)

    def test_discesa_costante(self):
        self.verifica(
            DISCESA, ["Trend Ribassista", "RSI Oversold", "MACD Negativo", "Sotto EMA20"],
            2, 3, 40, "RIDUZIONE", "bear-light")

    def test_golden_cross(self):
        self.verifica(
            [100.0] * 59 + [110.0],
            ["Golden Cross", "RSI Overbought", "Sopra Banda Superiore",
             "MACD Positivo", "Sopra EMA20"],
            4, 3, 57, "ACCUMULO", "bull-light")

    def test_death_cross(self):
        self.verifica(
            [100.0] * 59 + [90.0],
            ["Death Cross", "RSI Oversold", "Sotto Banda Inferiore",
             "MACD Negativo", "Sotto EMA20"],
            3, 4, 43, "RIDUZIONE", "bear-light")

    def test_acquisto(self):
        # RSI 66.7; con 20 prezzi SMA50 e MACD non sono disponibili.
        a = self.verifica(zigzag(100, 2, -1, quanti=20), ["RSI Positivo", "Sopra EMA20"],
                          2, 0, 100, "ACQUISTO", "bull")
        self.assertIsNone(a["sma50"])
        self.assertIsNone(a["macd"])

    def test_vendita(self):
        self.verifica(zigzag(100, -2, 1, quanti=20), ["Sotto EMA20"],
                      0, 1, 0, "VENDITA", "bear")

    def test_nessun_segnale(self):
        # 15 prezzi con RSI 33.3: nessuna regola scatta.
        self.verifica(zigzag(100, -2, 1, quanti=15), [], 0, 0, 50, "NEUTRO", "neutral")


if __name__ == "__main__":
    unittest.main()
