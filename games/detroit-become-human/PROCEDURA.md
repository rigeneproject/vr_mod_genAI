# Procedura utilizzata

Prova del 22 dicembre 2026, svolta con l'assistenza di Claude Code. I risultati valgono per un solo PC e un solo visore.

**In breve:** Detroit è risultato giocabile su Quest 3 per circa 51 minuti senza crash, usando VDXR con SteamVR chiuso. Non abbiamo raggiunto stabilmente i 72 FPS a circa 2560×1440.

## Sistema

| Componente | Valore |
|---|---|
| GPU | NVIDIA GeForce RTX 5070, 12 GB, driver 610.88 |
| CPU / RAM | AMD Ryzen 7 5700X / 32 GB |
| Sistema | Windows 11 Pro |
| Visore | Meta Quest 3 a 72 Hz, Virtual Desktop Streamer 1.34.25 |
| Runtime | VirtualDesktopXR 1.1.0 |
| Gioco | Steam, v09.10.2023, build 12158144 |

## 1. Ricerca della soluzione

Detroit usa un motore proprietario con Vulkan, quindi UEVR, dedicato a Unreal Engine, non è adatto. Abbiamo scelto la mod di adore11s, già in grado di gestire questa versione del gioco.

L'autore ha dichiarato di averne perso il sorgente e, il 17 novembre 2026, di avere [ripreso lo sviluppo](https://github.com/adore11s/Detroit-Become-Human-VR-Mod/issues/1). Il codice delle sue mod per [Beyond: Two Souls](https://github.com/adore11s/Beyond-Two-Souls-VR-Mod) e [Heavy Rain](https://github.com/adore11s/Heavy-Rain-VR-Mod) è pubblico.

## 2. Controllo dei file

Senza eseguire la mod:

- lettura degli script di avvio e disinstallazione;
- scansione con Microsoft Defender (definizioni 1.467.118.0): nessuna minaccia;
- ricerca nei binari di testi e funzioni legati a rete, avvio automatico e credenziali: nessuna traccia.

Il launcher inietta la DLL nel processo del gioco, come dichiarato dall'autore. Questi controlli riducono il rischio, ma non lo escludono.

## 3. Installazione

La mod ha riconosciuto il gioco e risolto 77 indirizzi su 77. Il log diagnostico si attiva con un file vuoto `profiles/debug_log.flag`.

## 4. Diagnosi del crash iniziale

I primi due avvii sono falliti subito, con SteamVR aperto. I due dump mostravano lo stesso errore:

```
0xC0000005 in VirtualDesktop.LibOVRRT64_1.dll+0xfcb2
chiamato da virtualdesktop-openxr.dll
```

**Ipotesi:** SteamVR e VDXR usavano contemporaneamente il collegamento di Virtual Desktop. Al terzo avvio, con SteamVR chiuso, il gioco è partito.

La causa non è dimostrata in modo definitivo: prima del terzo avvio avevamo anche spento l'HDR e portato la finestra da 1024×576 a 2560×1440.

## 5. Prestazioni

FPS ricavati dalla mediana del tempo per fotogramma nel log della mod. GPU e CPU sono medie del monitor, attivo dalle 15:58.

| Periodo | Finestra | FPS tipici | GPU | CPU |
|---|---|---|---|---|
| 15:38-15:56 | 2564×1421 | 41-46 | non misurata | non misurata |
| 15:57-16:03 | 1237×665 | 61-76 | 28% | 52% |
| 16:05-16:18 | 2544×1401 | 30 fissi | 27% | 34% |

- Nel periodo monitorato la GPU ha raggiunto al massimo 63 °C e 6,9 GB di memoria video.
- A 1237×665 un thread di Detroit occupava l'89% di un core: il limite sembrava la CPU.
- I 30 FPS fissi indicano un limite software, molto probabilmente reimpostato dal menu video. Nello stesso periodo la qualità grafica era stata portata al massimo.
- Il log della mod ha segnalato irregolarità di fluidità per tutta la sessione.

I dati grezzi sono in [dati/monitor-sistema-2026-12-22.csv](dati/monitor-sistema-2026-12-22.csv).

## 6. Da verificare

- FPS a 2560×1440 con limite a 90 e impostazioni consigliate
- Stabilità in sessioni più lunghe e in altri capitoli
- Funzionamento tramite SteamVR anziché VDXR
- Versione Epic Games e altri visori

## Ripetere il metodo con un altro gioco

1. Identificare motore, API grafica e mod esistenti.
2. Verificare licenza, provenienza e sicurezza dei file.
3. Provare il gioco senza VR e salvare una copia delle configurazioni.
4. Attivare i log e cambiare **una sola variabile per volta**.
5. Leggere log e dump prima di modificare altro.
6. Misurare nella stessa scena, annotando la risoluzione reale.
