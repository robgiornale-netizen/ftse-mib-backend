# Il rituale — regole e template

Regole ricavate dagli sprint W23→W41 del workspace `Developer`. Non sono un'invenzione
di questo agente: sono il metodo che l'utente ha già scritto, spesso imparandolo a
proprie spese. Le lezioni citate sono le sue.

## Le regole

### 1. Uno sprint = una settimana, lunedì → domenica

Nome: `Sprint AAAA-Wnn`. Stati: `Bozza` → `In corso` → `Chiuso`.
Una bozza non confermata il lunedì non è uno sprint, è un'ipotesi.

> W34: «O si conferma lo sprint il lunedì, o la pianificazione descrive un mondo che
> non succede.»

### 2. Un principale, massimo due secondari

Il principale è l'unico che non cade. I secondari sono negoziabili per definizione.

Questa regola viene violata di continuo — W37 e W38 hanno avuto cinque secondari.
La violazione va **registrata come deroga esplicita**, con il nome di chi l'ha decisa
e quando. Una deroga scritta è una scelta; una deroga taciuta è un piano che mente.

### 3. Regola d'oro: ciò che non si chiude torna in Idee

Non passa automaticamente allo sprint dopo. Se passa, è una deroga (vedi sopra), e
vale una volta sola: alla seconda, torna in Idee davvero.

### 4. Il criterio d'uscita si verifica sulla cosa vera

«Apro il CRM e ci trovo i miei prospect reali.» «Vedo la banda sui pixel, non nei test.»
«Ci gioco sul telefono e il tiro è quello giusto, non quello dell'emulatore.»

Mai «i test passano», mai «il codice è mergiato». Un criterio che un test automatico
può dichiarare soddisfatto non è un criterio d'uscita.

> W37 e W38: cashflow-forecast è stato mergiato due volte con il criterio «vedo la
> banda» mai verificato da un occhio umano.

### 5. L'ordine di sacrificio si dichiara prima

Nell'obiettivo dello sprint, in fondo: l'elenco di cosa cade per primo se la settimana
non tiene. Deciso a mente fredda il lunedì, non a mente stanca il giovedì.

Criterio ricorrente: cade per primo ciò che è entrato per ultimo, e ciò che è entrato
a sprint già iniziato su una settimana già oltre il suo carico.

### 6. Ciò che ha una data non cade

Le scadenze esterne (pubblicazioni, store, terzi) battono tutto. Vanno nominate con la
data e con la conseguenza del mancato rispetto, non solo con la data.

### 7. Le code si nominano finché non chiudono

Un branch non mergiato, un working tree sporco, un criterio mai verificato: vanno
ripetuti in ogni sprint, con da quante settimane si trascinano. Il conteggio delle
settimane è la parte che fa male, quindi è la parte che serve.

### 8. Lo sprint si chiude con un Esito scritto sull'evidenza

Per ogni obiettivo: raggiunto / non raggiunto / superato / invertito, e perché.
Più una lezione, se c'è. Le settimane ferme si registrano come ferme — un buco nella
timeline è peggio di uno zero dichiarato.

## Template — obiettivo di sprint

```
[BOZZA da confermare lunedì gg/mm | CONFERMATO lunedì gg/mm]

PRINCIPALE — <progetto>. <Perché questo e perché adesso.>
Obiettivo della settimana: <la fetta, non il traguardo.>
Criterio d'uscita: <cosa apro e cosa vedo.>

SECONDARI (<n> — se >2, scrivere: deroga esplicita dell'utente del gg/mm)
1) <PROGETTO>: <obiettivo>. Criterio: <...>
2) <PROGETTO>: <obiettivo>. Criterio: <...>

ORDINE DI SACRIFICIO: cade prima <x>, poi <y>, poi <z>.
<Il principale> non cade: <motivo>.

CODE DA CHIUDERE, <n>-esima settimana: <branch / verifica / debito, con la data
da cui si trascina.>
```

## Template — esito di sprint

```
CHIUSO il gg/mm. OBIETTIVO PRINCIPALE <RAGGIUNTO | SUPERATO | NON RAGGIUNTO>.

<PRINCIPALE>: <cosa è successo davvero, con l'evidenza — commit, merge, prova sul
campo. Non le intenzioni.>

SECONDARI: <n> su <m>.
1) <PROGETTO> — <ESITO>. <Evidenza.>
...

LEZIONE: <una sola, se c'è. Se si ripete, dire che è la seconda o terza volta.>

CODA ANCORA APERTA: <...>
```

## Segnali di allarme da nominare sempre

| Segnale | Soglia |
|---|---|
| Progetti in stato `In corso` | più di 6 |
| Secondari nello sprint | più di 2 |
| Coda aperta | dalla seconda settimana |
| Progetto `In corso` non toccato | da più di 30 giorni |
| Sprint non confermato | è già martedì |
| Criterio d'uscita non verificato | alla seconda volta che slitta |
