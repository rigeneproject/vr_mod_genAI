# Detroit: Become Human in VR con Meta Quest 3

Mod di [adore11s](https://github.com/adore11s/Detroit-Become-Human-VR-Mod) (licenza MIT), commit `8ad64fa5f6b06be061fe388a631f8a738c748e14`, inclusa **senza modifiche**. Offre stereoscopia nativa e tracciamento della testa 6DOF.

> **Software sperimentale.** L'autore avverte che sono possibili crash. EXE e DLL non sono firmati e il loro sorgente non è pubblico. Usali a tuo rischio.

## Requisiti

- Detroit: Become Human per PC, copia originale (provata solo la versione Steam v09.10.2023)
- Meta Quest 3 con Virtual Desktop, e Virtual Desktop Streamer sul PC
- SteamVR **installato**: la mod ne usa il loader OpenXR
- Virtual Desktop come runtime OpenXR attivo (VDXR)
- Gamepad consigliato

## Installazione

1. Avvia il gioco una volta senza VR, attendi la compilazione degli shader e imposta la grafica come sotto. Poi esci dal menu.
2. Copia la cartella `DETROIT_VR_MOD` accanto a `DetroitBecomeHuman.exe`.
3. **Chiudi SteamVR.** Nella nostra prova, con SteamVR aperto il gioco si chiudeva all'avvio.
4. Collega il Quest 3 con Virtual Desktop.
5. Avvia `Play Detroit in VR.cmd` come utente normale. Lo script suggerisce di avviare SteamVR: con questa configurazione non farlo.

`F6` ricentra la vista. I due stick premuti insieme aprono il pannello VR.

## Impostazioni grafiche

| Voce | Valore |
|---|---|
| Modalità | Finestra |
| VSync, Bloom, Motion Blur, SSR, occlusione ambientale | Disattivati |
| Profondità di campo | Bassa |
| Scala di risoluzione | Non modificarla |
| Risoluzione della finestra | 2560×1440 più nitida; più bassa per maggiore fluidità |

## Problemi noti

| Sintomo | Cosa fare |
|---|---|
| Si chiude subito, prima dell'immagine | Chiudi SteamVR e riprova |
| 30 FPS esatti e fissi | Le opzioni video hanno reimpostato il limite: esci e riavvia con lo script |
| Il limite torna sempre a 30 | `LOCK_SETTINGS=1` in `Play Detroit in VR.cmd`; blocca però il salvataggio di tutte le opzioni grafiche |
| Immagine sfocata | Controlla la dimensione reale della finestra di gioco |
| Primo avvio lento o a scatti | È la compilazione degli shader stereo |

## Integrità e disinstallazione

Le impronte dei file sono in [SHA256SUMS](SHA256SUMS). Per rimuovere la mod usa `Uninstall VR mod.cmd`.

Se condividi `*.dmp`, `crash_reports` o `detroit_vr_debug.log`, controllali prima: possono contenere dati del tuo PC.

[Come siamo arrivati a questa configurazione](PROCEDURA.md)
