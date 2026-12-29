import pandas as pd
tabelle = pd.read_csv("lieferungen.csv")
tabelle["verspaetung"] = tabelle["lieferzeit_tatsaechlich"] - tabelle["lieferzeit_geplant"]
#print(tabelle)

print(tabelle.groupby("lieferant")["verspaetung"].mean().round(2).sort_values(ascending=False))

import matplotlib.pyplot as plt
ergebnis = tabelle.groupby("lieferant")["verspaetung"].mean().round(2).sort_values(ascending=False)
ergebnis.plot(kind="bar")
plt.title("Durchschnittliche Verspaetung pro Lieferant")
plt.ylabel("Tage (Durchschnitt)")
plt.tight_layout()
plt.savefig("verspaetung_pro_lieferant.png")
plt.show()