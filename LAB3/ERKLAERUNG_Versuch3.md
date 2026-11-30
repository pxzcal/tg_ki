# Versuch 3 – Fourieranalyse und Spracherkennung

**Ziel:** Ein Spracherkenner für „Hoch“, „Tief“, „Links“, „Rechts“. Jedes Wort hat ein
typisches Frequenzmuster (Spektrum), deshalb vergleicht man Spektren statt Zeitsignale.

**1. Mundharmonika (Grundlagen FFT).** Ton mit dem PicoScope aufnehmen, `np.fft.fft()`
liefert das Spektrum. Eintrag n bedeutet n Schwingungen in der Aufnahme, in Hertz:
f = n / (M·Δt). Bei 50 ms Aufnahme ist die Auflösung 1/50 ms = 20 Hz.
Ergebnis: Grundfrequenz ≈ 880 Hz. (`load_scope_csv`, `amplitude_spectrum`)

**2. Sprache aufnehmen und analysieren.**
- `record_word` nimmt per PyAudio 2 s auf, `record_block` 5 Wörter pro Befehl.
- `trigger_cut`: Der erste 10-ms-Block, der lauter ist als 20 % des lautesten Blocks,
  gilt als Wortanfang. Ab dort wird 1 s ausgeschnitten, damit alle Wörter gleich beginnen.
- `windowed_spectrum`: Das Signal wird in 512-Sample-Stücke zerlegt (50 % Überlappung),
  jedes Stück mit einem Gaußfenster gewichtet, per FFT transformiert, und die
  Leistungsspektren werden gemittelt (Wurzel am Ende). Das Fenster verhindert harte
  Ränder und damit falsche hohe Frequenzen. Das Mitteln ergibt ein stabiles Spektrum.

**3. Spracherkennung (Prototypen-Klassifikator).**

    Wort → Trigger → Windowing-Spektrum → Korrelation mit 4 Referenzen → Maximum

- **Referenzen:** Mittelwert der Trainingsspektren pro Befehl (Sprecher A).
  `train_Hoch_A_1` ist ausgeschlossen, weil ein Störgeräusch den Trigger verfälscht.
- **`pearson`:** misst, wie ähnlich die *Form* zweier Spektren ist (1 = gleich, 0 = kein
  Zusammenhang). Die Lautstärke spielt dabei keine Rolle.
- **`recognize` / `evaluate`:** Erkannt wird der Befehl mit der höchsten Korrelation,
  dazu werden Detektions- und Fehlerrate berechnet.

| Test | Detektionsrate | Fehlerrate |
|------|---------------:|-----------:|
| Sprecher A (wie Training) | 100 % | 0 % |
| Sprecher B (fremd) | 30 % | 70 % |

**Verständnis.**
- Vokale entstehen durch fastperiodische Stimmbandschwingungen. Der Mund-Rachen-Raum
  verstärkt dabei bestimmte Frequenzbereiche, die **Formanten**. Sie machen die Wörter
  unterscheidbar.
- Ein fremder Sprecher hat eine andere Grundfrequenz und andere Formanten, die
  Referenzen passen deshalb nur zu Sprecher A.
- Die Referenzen korrelieren untereinander hoch (0,72–0,93), weil alle Sprachspektren
  ihre meiste Energie bei tiefen Frequenzen haben. Ähnliche Vokale (Tief/Links: „i“)
  werden daher leicht verwechselt.
- Unschärferelation: Ein längeres Fenster löst Frequenzen feiner auf, aber die
  Zeit gröber.
- Grenze des Verfahrens: Das gemittelte Spektrum verliert die Reihenfolge der Laute.
  Bessere Erkenner nutzen Spektrogramme und viele Sprecher.
