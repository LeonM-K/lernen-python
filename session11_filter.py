import pandas as pd
tabelle = pd.read_csv("lieferungen.csv")
tabelle["verspaetung"] = tabelle["lieferzeit_tatsaechlich"] - tabelle["lieferzeit_geplant"]
#print(tabelle.head())
#verspaetung_mueller = tabelle[(tabelle["lieferant"] == "Mueller AG") & (tabelle["verspaetung"] > 3)]
#print(len(verspaetung_mueller))
#print(verspaetung_mueller)
verspaetungen_alle = tabelle[tabelle["verspaetung"] > 3]
ergebnis = verspaetungen_alle.groupby("lieferant")["verspaetung"].count()

import matplotlib.pyplot as plt
ergebnis.plot(kind="bar")
plt.title("Anzahl verspätete Lieferungen die mehr als 3 Tage zu spät kamen pro Lieferant")
plt.ylabel("Verspätete Lieferungen")
plt.tight_layout()
plt.savefig("starke_verspaetungen.png")
plt.show()
