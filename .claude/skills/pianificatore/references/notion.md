# Notion — dove sono i dati

Workspace `Developer`: pagina radice
`https://app.notion.com/p/36ac1e849c4d81fc9f9bd8d4250b6e9a`.
Quattro database collegati fra loro.

## Data source URL

| Database | Data source |
|---|---|
| Progetti | `collection://36780d3a-9f20-4ad9-aeda-2f1fe388d97e` |
| Sprint | `collection://67ef40a9-850f-46a7-bcb4-3ccb1185876a` |
| Idee | `collection://a4849ec3-7d37-443d-a7ca-755fa10e0ccb` |
| Patch | `collection://5c5ce74e-abce-468d-8a20-fc064ddff3a2` |

Gli ID sono stabili. Se una query fallisce con "not found", rifai un `notion-fetch`
sulla pagina radice invece di indovinare.

## Schema — Progetti

- `Nome` (title), `Stato` (select: Idea, In corso, Pausa, Done, Archiviato)
- `Priorità` (select: Alta, Media, Bassa)
- `Piattaforma` (select: Desktop, Mobile, Web, Script/CLI)
- `Stack` (multi-select), `Cartella locale` (text)
- `Sprint (principale)`, `Sprint (secondario)`, `Idee`, `Patch` (relation)
- `Ultima modifica` (last_edited_time, sola lettura)

## Schema — Sprint

- `Nome` (title), `Periodo` (date range, lunedì→domenica)
- `Stato` (select: Bozza, Pianificato, In corso, Chiuso)
- `Obiettivo release` (text) — il piano, col template in `rituale.md`
- `Esito` (text) — la retrospettiva, scritta alla chiusura
- `Release fatta` (checkbox)
- `Progetto principale`, `Progetti secondari`, `Idee`, `Patch` (relation)

## Schema — Idee (il backlog)

- `Titolo` (title), `Stato` (select: Da valutare, Approvata, Rifiutata, Implementata)
- `Priorità` (select), `Note` (text), `Creata` (created_time)
- `Progetto`, `Sprint` (relation)

`Approvata` = candidata vera per uno sprint. `Da valutare` = non ancora decisa,
non metterla in uno sprint senza chiedere.

## Query pronte

Lo sprint corrente e i due adiacenti — `notion-query-data-sources`, mode `rows`,
data source Sprint, sort `Periodo` discendente, limit 5. Filtrare a mano per data:
il `Periodo` è un range e il filtro strutturato sul range è scomodo.

Progetti aperti, dal più trascurato:

```json
{"mode":"rows","data_source_url":"collection://36780d3a-9f20-4ad9-aeda-2f1fe388d97e",
 "limit":60,"sort":[{"property":"Ultima modifica","direction":"ascending"}],
 "filter":{"type":"property","property":"Stato","propertyType":"select",
           "operator":"enum_is","value":{"type":"exact","value":"In corso"}}}
```

Backlog approvato:

```json
{"mode":"rows","data_source_url":"collection://a4849ec3-7d37-443d-a7ca-755fa10e0ccb",
 "limit":60,"sort":[{"property":"Creata","direction":"descending"}],
 "filter":{"type":"property","property":"Stato","propertyType":"select",
           "operator":"enum_is","value":{"type":"exact","value":"Approvata"}}}
```

## Limiti noti della connessione

- **Query su più data source in una sola chiamata richiede il piano Business.** Con
  il piano attuale fallisce con un upsell. Fai una query per data source e incrocia
  le relation a mano: i valori sono array JSON di URL di pagina.
- `mode: "sql"` ha lo stesso limite sul multi-data-source; `mode: "rows"` su una sola
  sorgente funziona sempre ed è quello da usare.
- Le relation tornano come URL, non come nomi. Per il nome serve una seconda query
  sul data source di destinazione, oppure un `notion-fetch` sulla singola pagina.

## Scritture (solo dopo ok esplicito)

- Aggiornare `Stato` e `Esito` di uno sprint: `notion-update-page` sulla pagina sprint.
- Creare lo sprint della settimana nuova: `notion-create-pages` sul database Sprint,
  con `Periodo` lunedì→domenica e `Stato = Bozza`.
- Spostare un fronte non chiuso in Idee: `notion-create-pages` sul database Idee con
  la relation al progetto.

Prima di ogni scrittura, mostra il testo esatto e aspetta. Vedi la regola zero.
