# VR Mod GenAI

Procedure, strumenti e pacchetti per portare in realtà virtuale giochi PC tradizionali, con l'aiuto di agenti AI.

## Giochi

| Gioco | Visore provato | Stato | Documentazione |
|---|---|---|---|
| Detroit: Become Human (Steam, v09.10.2023) | Meta Quest 3 + Virtual Desktop | Sperimentale, giocabile nella nostra prova | [Guida](games/detroit-become-human/README.md) · [Procedura](games/detroit-become-human/PROCEDURA.md) |

I pacchetti pronti sono nella pagina [Releases](../../releases).

## Contenuto

- `games/<gioco>/`: mod, guida, procedura e misure per ogni gioco
- `tools/monitor.ps1`: registra CPU, GPU, RAM e processi durante il gioco, in sola lettura (GPU NVIDIA)
- `.github/workflows/`: verifica i file e crea la release

## Paternità e licenze

La mod VR di Detroit **non è stata sviluppata in questo progetto**. È opera di [adore11s](https://github.com/adore11s/Detroit-Become-Human-VR-Mod), distribuita con licenza MIT e inclusa qui senza modifiche. Questo progetto aggiunge verifica, diagnosi, misure e documentazione per Quest 3.

Documenti e strumenti originali di questo repository: licenza MIT, vedi [LICENSE](LICENSE).

Progetto non ufficiale, non affiliato a Quantic Dream, Sony, Meta o Virtual Desktop. Non contiene file del gioco: serve una copia originale.
