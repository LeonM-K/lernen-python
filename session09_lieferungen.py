# Session 9: Lieferdaten mit pandas auswerten
# Die Datei lieferungen.csv enthaelt 200 ERFUNDENE Lieferungen zum Ueben.
# Spalten: lieferung_id, lieferant, produkt, menge,
#          lieferzeit_geplant (in Tagen), lieferzeit_tatsaechlich (in Tagen)
# Schreib deinen Code jeweils unter die Aufgabe.


# ----------------------------------------------------------
# Schritt 1: Eine groessere Datei ansehen
# Bei 200 Zeilen willst du nicht alles ausgeben. Dafuer gibt es zwei Helfer:
#   tabelle.head()   zeigt nur die ersten 5 Zeilen
#   tabelle.shape    zeigt (Anzahl Zeilen, Anzahl Spalten)
#
# Aufgabe 1: Lies lieferungen.csv mit pandas ein (wie in Session 8).
#            Gib dann tabelle.head() und tabelle.shape aus.

import pandas as pd
tabelle = pd.read_csv("lieferungen.csv")
print(tabelle.head())
#print(tabelle.shape)

#
# Erwartete Ausgabe:
#    lieferung_id        lieferant     produkt  menge  lieferzeit_geplant  lieferzeit_tatsaechlich
# 0          1001     Schmidt GmbH   Schrauben    100                   8                        6
# 1          1002   Nordtrans GmbH      Federn   1000                   9                       11
# 2          1003  Krause und Sohn   Schrauben    200                  10                       10
# 3          1004     Schmidt GmbH   Schrauben    500                  10                       12
# 4          1005       Mueller AG  Dichtungen    500                   6                        7
# (200, 6)
#
# Frage: Wie lange haette deine Schleife aus Session 7 fuer 200 Zeilen gebraucht,
#        wenn du die Datei von Hand zerlegen muesstest? Und wie viele Zeilen Code
#        brauchst du jetzt?



# ----------------------------------------------------------
# Schritt 2: Eine neue Spalte berechnen
# Mit Spalten kannst du rechnen, als waeren es einzelne Zahlen.
# pandas rechnet dann fuer alle 200 Zeilen auf einmal.
# Eine neue Spalte legst du an, indem du ihr einen Namen gibst und etwas zuweist:
#
# tabelle["verspaetung"] = tabelle["lieferzeit_tatsaechlich"] - tabelle["lieferzeit_geplant"]
#
# Aufgabe 2: Lege die Spalte "verspaetung" an (tatsaechlich minus geplant)
#            und gib danach wieder tabelle.head() aus.
#            Ein Minus-Wert heisst: Die Lieferung war frueher da als geplant.

tabelle["verspaetung"] = tabelle["lieferzeit_tatsaechlich"] - tabelle["lieferzeit_geplant"]
print(tabelle.head())
#
# Erwartete Ausgabe:
#    lieferung_id        lieferant     produkt  menge  lieferzeit_geplant  lieferzeit_tatsaechlich  verspaetung
# 0          1001     Schmidt GmbH   Schrauben    100                   8                        6           -2
# 1          1002   Nordtrans GmbH      Federn   1000                   9                       11            2
# 2          1003  Krause und Sohn   Schrauben    200                  10                       10            0
# 3          1004     Schmidt GmbH   Schrauben    500                  10                       12            2
# 4          1005       Mueller AG  Dichtungen    500                   6                        7            1



# ----------------------------------------------------------
# Schritt 3: Wer liefert am unpuenktlichsten?
# Mit groupby kennst du die Summe. Genauso geht der Durchschnitt (mean):
#
print(tabelle.groupby("lieferant")["verspaetung"].mean().round(2).sort_values(ascending=False))
#
# Mit .round(2) rundest du auf zwei Nachkommastellen,
# mit .sort_values(ascending=False) sortierst du vom groessten zum kleinsten Wert.
#
# Aufgabe 3: Gib die durchschnittliche Verspaetung je Lieferant aus,
#            gerundet auf 2 Stellen und sortiert, der schlechteste zuerst.
#
# Erwartete Ausgabe:
# lieferant
# Mueller AG         2.43
# Nordtrans GmbH     1.42
# Bauer KG           0.47
# Krause und Sohn    0.13
# Schmidt GmbH       0.00
# Name: verspaetung, dtype: float64



# ----------------------------------------------------------
# Schritt 4: Wie viele Lieferungen sind stark verspaetet?
# Das Filtern kennst du aus Session 8. Mit len() zaehlst du die Zeilen:

#
stark_verspaetet = tabelle[tabelle["verspaetung"] > 3]
print(len(stark_verspaetet))
#
# Aufgabe 4: Zaehle die Lieferungen, die mehr als 3 Tage zu spaet waren.
#
# Erwartete Ausgabe:
# 28
max_verspaetet = tabelle["verspaetung"].max()
min_verspaetet = tabelle["verspaetung"].min()

print(max_verspaetet, min_verspaetet)