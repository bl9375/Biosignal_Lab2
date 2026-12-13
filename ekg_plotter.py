"""
Plottet das EKG-Signal aus der Textdatei (ein Wert pro Zeile).

Installation (einmalig):  pip install matplotlib numpy
Start:                    python ekg_plotter.py
Die Textdatei muss im selben Ordner liegen wie dieses Skript.
"""

import re
import numpy as np
import matplotlib.pyplot as plt

DATEI = "arduino_log.csv"
START = 10000      # ab welchem Messwert gezeigt wird
ANZAHL = 500       # wie viele Werte gezeigt werden (wie alter Serial Plotter)
GLAETTEN = True    # True = Netzbrummen (50 Hz) herausfiltern

# Datei einlesen: nur Zeilen mit Zahlen nehmen (erste Zeile ist Datenmüll)
roh = open(DATEI, "rb").read()
werte = np.array([int(z) for z in re.split(rb"\r?\n", roh) if z.strip().isdigit()], float)

# Gleitender Mittelwert über 5 Werte entfernt das Zittern in der Kurve
if GLAETTEN:
    werte = np.convolve(werte, np.ones(5) / 5, mode="same")

x = np.arange(START, START + ANZAHL)
y = werte[START:START + ANZAHL]

plt.figure(figsize=(12, 4))
plt.plot(x, y, color="blue", linewidth=1)
plt.xlabel("Sample")
plt.ylabel("ADC-Wert")
plt.grid(True, color="#eeeeee")
plt.tight_layout()
plt.show()
