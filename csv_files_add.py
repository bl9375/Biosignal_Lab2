import pandas as pd

# Dateinamen in der richtigen Reihenfolge eintragen
FILES = ["arduino_log_5min_rad.csv", "arduino_log_ruhe_1Teil.csv", "arduino_log_ruhe_2Teil.csv"]
OUTPUT = "arduino_log_gesamt.csv"

teile = []
offset = 0

for nr, file in enumerate(FILES, start=1):
    df = pd.read_csv(file, sep=";")
    df["timestamp_us"] = df["timestamp_us"] - df["timestamp_us"].iloc[0] + offset
    df["messung"] = nr
    teile.append(df)
    # nächste Datei startet ein Intervall nach dem letzten Wert
    offset = df["timestamp_us"].iloc[-1] + 194

gesamt = pd.concat(teile, ignore_index=True)
gesamt.to_csv(OUTPUT, sep=";", index=False)

print(f"{len(gesamt)} Zeilen gespeichert in {OUTPUT}")
print(f"Gesamtdauer: {gesamt['timestamp_us'].iloc[-1] / 1e6:.1f} s")