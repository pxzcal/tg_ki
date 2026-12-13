# Versuch 4 – Lineare zeitinvariante Systeme

**Ziel:** Teil 1 misst den Frequenzgang eines RLC-Schwingkreises über seine Sprungantwort.
Teil 2 baut eine digitale Frequenzweiche, die Musik mit FFT-Filtern auf Tief-, Mittel- und
Hochtöner aufteilt.

## Teil 1: RLC-Reihenschwingkreis (R = 10 Ω, L = 100 mH, C = 10 nF)

    Rechteck 0→1 V → Sprungantwort → glätten → ableiten = Impulsantwort → FFT = Frequenzgang

**Im Labor (selbst machen):**
1. Schaltung aufbauen: Generator → R → L → C → Masse. Oszilloskop Kanal A an den Generator
   (Uin), Kanal B über den Kondensator (Uout).
2. Generator: Rechteck, FREQ 100.0 Hz, AMPL 500.0 mVpp, DC Offset 0.250 VDC.
   Damit springt Uin von 0 V auf 1 V, also ein **Einheitssprung**: die gemessene Antwort ist
   direkt die Sprungantwort. (Der Generator rechnet mit 50 Ω Last; am hochohmigen Oszilloskop
   verdoppelt sich die Spannung, deshalb 500 mVpp → 1 V.)
3. PicoScope (Einstellungen in `Versuch_4.pssettings`): genau **eine Periode** (10 ms) anzeigen,
   als CSV exportieren und als `LAB4/messungen/rlc_rechteck.csv` speichern.
4. Zeitbasis, Spannungsbereich und Abtastrate notieren.

**Im Notebook (vorbereitet):**
- `cut_step_response`: schneidet von der steigenden bis zur fallenden Flanke aus (5 ms).
- `moving_average`: gleitender Mittelwert, Breite 50, mit `np.convolve`.
- `np.gradient` / Sprunghöhe → Impulsantwort h(t).
- `frequency_response`: FFT · Δt → Bode-Diagramm (Betrag in dB, Phase in °), gegen die Theorie.
- Theorie: f_res = 1 / (2π·√(LC)) ≈ **5,03 kHz**. Frequenzauflösung = 1 / 5 ms = 200 Hz.
- Zu erwarten: Überhöhung bei der Resonanz, darüber Abfall mit −40 dB/Dekade, Phase von 0° auf −180°.

## Teil 2: Digitale Frequenzweiche

**Selbst beitragen:** ein Musikstück mit breitem Spektrum (Bass bis Becken), als
`LAB4/messungen/musik.mp3` ablegen (oder `MUSIC_FILE` anpassen), Startzeit `CLIP_START` wählen.
Vorher `pip install librosa` (ist auf dem Rechner noch nicht installiert).

**Im Notebook (vorbereitet):**
- a) Einlesen mit `librosa.load(sr=None)`, 10 s Ausschnitt, Kurve + Spektrogramm.
- b) Blöcke à 1024 Samples (letzter Block mit Nullen aufgefüllt).
- c) Grenzen im Überlappungsbereich: Tiefpass 400 Hz, Hochpass 3000 Hz.
  Wellenzahl k = f · 1024 / f_s (bei 44,1 kHz: k = 9 und k = 70).
- d) Ideale Filter: Maske über min(j, N − j), damit ist sie spiegelsymmetrisch und die
  inverse FFT reell. Kontrolle: Summe der drei Bänder = Original.
- e) Anhören mit `IPython.display.Audio`. Erwartung: hörbare Knackser an den Blockgrenzen,
  weil ideale Filter hart abschneiden und jeder Block einzeln gefiltert wird.

## Status
Code läuft mit synthetischen Daten (Selbsttest am Ende des Notebooks). Alle Stellen mit
**TODO** brauchen echte Messdaten bzw. die Auswertung nach dem Versuch.
