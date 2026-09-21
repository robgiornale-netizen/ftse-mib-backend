# Installazione

Qui dentro la skill si attiva solo nelle sessioni aperte su questo repository, che
è il backend FTSE MIB e con la pianificazione non c'entra nulla. Sta qui perché è
il repo a cui questa sessione aveva accesso.

Per averla ovunque, copia la cartella in `~/.claude/skills/`:

```
cp -r .claude/skills/pianificatore ~/.claude/skills/
```

Da quel momento si attiva in qualunque sessione, anche fuori da un repo. In
alternativa, se preferisci tenerla versionata, spostala nel repo `jarvis-agent`,
che è dove vive il resto dell'automazione.

## Prerequisiti

- **Notion**: connettore collegato, con accesso al workspace `Developer`. Obbligatorio.
- **Google Calendar**: facoltativo. Serve solo a sapere quante ore restano in una
  giornata. Al momento la connessione non ha i permessi di lettura del calendario
  (errore `Insufficient scope`): si riautorizza da claude.ai, Impostazioni →
  Connettori. Senza, la skill funziona lo stesso e chiede le ore all'utente.

## Uso

Basta chiedere in linguaggio naturale — "pianifica la settimana", "come sto messo",
"cosa faccio oggi", "chiudi lo sprint" — oppure invocarla per nome con
`/pianificatore`.

## Renderla automatica

La skill da sola non parte da sé. Per il rituale del lunedì mattina serve una
Routine schedulata che apra una sessione e le mandi il prompt di apertura settimana.
Va creata una volta sola, e va chiesta esplicitamente: non è stata creata insieme
alla skill.
