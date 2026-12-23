# Come è stata adattata re6vr

1. **Confronto delle versioni.** Gli indirizzi della mod originale non corrispondevano al nostro `BH6.exe` (1.0.6.165, compilato il 17/05/2013, SHA-256 `7D30DFD5…E1AD4F6`).
2. **Ricerca delle firme.** Le funzioni sono state ritrovate dai loro byte iniziali; variabili globali e tabelle delle classi sono state ricavate dal codice che le usa.
3. **Verifica.** `strumenti/verifica_indirizzi.py` ricava di nuovo tutto da `BH6.exe`, in sola lettura, e lo confronta con il sorgente.

| Elemento | re6vr originale | Nostro eseguibile |
|---|---|---|
| GetViewMatrix | `005F80B0` | `005F7270` |
| MakeViewMatrix | `00E6FD20` | `00E69F30` |
| Fase di rendering | `00F3EA30` | `00F383C0` |
| PushOrg | `004F9950` | `004F92F0` |
| Reset della camera | `004FF9B0` | `004FF350` |
| Puntatore sBioCamera | `0186E23C` | `0186423C` |
| Puntatore sRender | `0186E8BC` | `018648BC` |

## Modifiche al codice

- Costanti qui sopra, in `cam_steer.cpp` e `cam_hook.cpp`. I commenti e alcuni messaggi del log citano ancora gli indirizzi originali.
- `game_build.h`: gli agganci alla camera non vengono installati se l'eseguibile è diverso da quello verificato.
- `mem_cam.cpp`: sonda di ricerca disattivata, perché le sue tabelle non sono state adattate.

Sono esclusi gli strumenti di ricerca, il proxy `dinput8` e i programmi di prova dell'originale.

## Compilazione

`.github/workflows/build-re6.yml` scarica OpenXR 1.1.63 e MinHook 1.3.4 controllandone l'impronta, compila a 32 bit, prova il caricamento della DLL e salva il pacchetto in `dist/`.

## Prima prova (23/12/2026, Quest 3 con Virtual Desktop)

- Schermo virtuale funzionante a 1920×1080, 72 FPS per buona parte della prova con cali fino a circa 45.
- Tracciamento della testa mai attivato: il percorso relativo delle impostazioni non era più valido dopo che il gioco cambia cartella di lavoro. Ora `log.cpp` lo rende assoluto all'avvio e la compilazione lo verifica.
- Due avvii terminati con errore `0xC0000409` in `VirtualDesktop.LibOVRRT32_1.dll`. Causa non ancora accertata.

## Seconda prova (23/12/2026)

- Tracciamento della testa attivo in orizzontale e verticale; `F9` ricentra.
- Circa 39 FPS in gioco, con GPU al 26% e thread più carico al 71% di un core: il limite non è la potenza del PC.
- La mod copiava l'immagine due volte per fotogramma (3,7 ms ciascuna), perché RE6 chiude due scene per fotogramma. `frame_timing.h` copia ora solo l'ultima e scrive nel log quanto durano gioco, copia, attesa del visore e presentazione. Effetto sugli FPS da misurare.
- Errore `0xC0000409` in `VirtualDesktop.LibOVRRT32_1.dll` in tutte e tre le sessioni, probabilmente alla chiusura.
