"""
EKG-Plot fuer arduino_log.csv (Lab 2)

Aufruf:  python plot_ekg.py
         python plot_ekg.py andere_datei.csv

Die CSV muss im selben Ordner liegen (oder Pfad angeben).
Spalten: timestamp_us ; adc
"""
import sys
import pandas as pd
import matplotlib.pyplot as plt

# ---- Einstellungen ----
CSV_FILE = sys.argv[1] if len(sys.argv) > 1 else "arduino_log_gesamt.csv"
WINDOW_S = 10        # Laenge des Ausschnitts in Sekunden (Mitte der Aufnahme)

# ---- Daten laden ----
df = pd.read_csv(CSV_FILE, sep=";")
t = (df["timestamp_us"] - df["timestamp_us"].iloc[0]) / 1e6   # Zeit in s ab Start
adc = df["adc"]

# ---- Abtastrate aus den Arduino-Zeitstempeln ----
dt_ms = df["timestamp_us"].diff().dropna() / 1000
fs = 1000 / dt_ms.mean()
dauer = t.iloc[-1]

print(f"Datei:        {CSV_FILE}")
print(f"Samples:      {len(df)}")
print(f"Dauer:        {dauer:.2f} s")
print(f"Abtastrate:   {fs:.1f} Hz (Mittel)")
print(f"Intervall:    {dt_ms.mean():.3f} ms (min {dt_ms.min():.3f} / max {dt_ms.max():.3f})")

# ---- Ausschnitt in der Mitte waehlen ----
if dauer > WINDOW_S:
    mitte = dauer / 2
    mask = (t >= mitte - WINDOW_S / 2) & (t <= mitte + WINDOW_S / 2)
    titel_zoom = f"EKG – mittlere {WINDOW_S} s"
else:
    mask = pd.Series(True, index=t.index)   # Aufnahme kuerzer als Fenster -> alles
    titel_zoom = f"EKG – gesamte Aufnahme ({dauer:.1f} s)"

# ---- Plots ----
fig, axes = plt.subplots(3, 1, figsize=(12, 9))

# 1) Gesamte Aufnahme
axes[0].plot(t, adc, lw=0.5)
axes[0].set_title("EKG – gesamte Aufnahme")
axes[0].set_xlabel("Zeit (s)")
axes[0].set_ylabel("ADC-Wert")

# 2) Ausschnitt
axes[1].plot(t[mask], adc[mask], lw=0.8)
axes[1].set_title(titel_zoom)
axes[1].set_xlabel("Zeit (s)")
axes[1].set_ylabel("ADC-Wert")

# 3) Abtastintervalle (zeigt, wie gleichmaessig gemessen wurde)
axes[2].hist(dt_ms, bins=50)
axes[2].set_title(f"Abtastintervalle – Mittel {dt_ms.mean():.3f} ms ≈ {fs:.0f} Hz")
axes[2].set_xlabel("Intervall (ms)")
axes[2].set_ylabel("Anzahl")

for ax in axes:
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("ekg_plot.png", dpi=150)   # Bild fuer den Bericht
plt.show()
