import time
import numpy as np
import pyaudio

# Parameter aus der Vorlage (Listing 4.1)
FORMAT = pyaudio.paInt16
SAMPLEFREQ = 44100
FRAMESIZE = 1024
NOFFRAMES = 88  # 88 * 1024 Samples = ca. 2.04 Sekunden

words = ["Hoch", "Tief", "Links", "Rechts"]


def record_word():
  p = pyaudio.PyAudio()
  stream = p.open(
      format=FORMAT,
      channels=1,
      rate=SAMPLEFREQ,
      input=True,
      frames_per_buffer=FRAMESIZE,
  )
  data = stream.read(NOFFRAMES * FRAMESIZE)
  decoded = np.frombuffer(data, dtype=np.int16)
  stream.stop_stream()
  stream.close()
  p.terminate()
  return decoded


# --- HIER DEN JEWEILIGEN DURCHGANG EINSTELLEN ---
# Block 1: prefix = "train", speaker = "A"
# Block 2: prefix = "test",  speaker = "A"
# Block 3: prefix = "test",  speaker = "B"

prefix = "train"
speaker = "A"

print(f"Starte Durchgang: {prefix} fuer Sprecher {speaker}")
for w in words:
  for i in range(1, 6):
    input(
        f"\nDruecke [ENTER] und sage direkt danach deutlich '{w}' (Wort {i}/5)..."
    )
    print("Aufnahme laeuft (ca. 2 Sek)...")
    audio = record_word()
    filename = f"{prefix}_{w}_{speaker}_{i}.npy"
    np.save(filename, audio)
    print(f"-> Gespeichert als: {filename}")

print("\nDieser Block ist vollstaendig abgeschlossen!")