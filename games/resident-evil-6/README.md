# Resident Evil 6 VR per Quest 3 (sperimentale)

> **Sperimentale**: schermo virtuale e tracciamento della testa funzionano su Quest 3, ma con circa 39 FPS in gioco e un errore alla chiusura. Non è una release.

Adattamento di [re6vr](https://github.com/pingguocheng/re6vr) (licenza MIT, commit `557a457`) all'eseguibile Steam `BH6.exe` 1.0.6.165.

## Cosa aspettarsi

- Schermo cinematografico virtuale con l'immagine del gioco.
- La rotazione della testa orienta la camera (orizzontale e verticale). `F9` ricentra.
- **Non** c'è 3D stereoscopico: nelle prove dell'autore causava crash entro 4 secondi, quindi qui è disattivato.
- **Non** c'è movimento della testa nello spazio (6DOF).

## Installazione

1. Chiudi il gioco. Controlla che nella sua cartella non esista già un `d3d9.dll` di un'altra mod.
2. Estrai lo ZIP nella cartella che contiene `BH6.exe`.
3. Collega il visore con Virtual Desktop, poi avvia il gioco da Steam.

Il registro della prova è `re6vr/re6vr.log`, nella cartella del gioco.

## Disinstallazione

Elimina `d3d9.dll`, `openxr_loader.dll`, `re6vr_logdir.txt`, le cartelle `re6vr` e `licenze`, `LEGGIMI-RE6VR.md` e gli eventuali `re6vr_trace.txt`, `re6vr_early.txt`, `re6vr_crash.txt`.

## Dettagli

Vedi [PROCEDURA.md](https://github.com/rigeneproject/vr_mod_genAI/blob/re6-re6vr-port/games/resident-evil-6/PROCEDURA.md). Progetto non affiliato a Capcom; non contiene file del gioco.
