import pandas as pd
tabelle = pd.read_csv("lieferungen.csv")
tabelle["verspaetung"] = tabelle["lieferzeit_tatsaechlich"] - tabelle["lieferzeit_geplant"]

gesamt = tabelle.groupby("lieferant")["lieferung_id"].count()

stark = tabelle[tabelle["verspaetung"] > 3]
stark_anzahl = stark.groupby("lieferant")["verspaetung"].count()

quote = stark_anzahl / gesamt

quote_prozent = (quote * 100).fillna(0).round(1)

#print(stark_anzahl)
#print(quote.round(2).fillna(0))

print(quote_prozent)

import matplotlib.pyplot as plt
quote_prozent.plot(kind="bar")
plt.title("Quote stark verspäteter Lieferungen (mehr als 3 Tage) pro Lieferant")
plt.ylabel("in Prozent (%)")
plt.tight_layout()
plt.savefig("quote_starke_verspaetungen.png")
plt.show()