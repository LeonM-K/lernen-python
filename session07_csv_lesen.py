# Session 7: Daten aus einer Datei lesen
# Bisher standen alle Werte direkt im Code. In der Praxis kommen Daten aus Dateien.
# Eine CSV-Datei ist eine einfache Textdatei: Jede Zeile ist ein Datensatz,
# die Werte in einer Zeile sind durch Kommas getrennt.
# Heute liest du die Datei lager.csv (liegt im selben Ordner) mit reinem Python.
# Spaeter macht das pandas fuer dich in einer Zeile. Du verstehst dann, was darunter passiert.
# Regel wie immer: Du schreibst den Code selbst unter die Aufgaben.

# Diese zwei Funktionen kennst du aus Session 4. Sie sind schon fertig.
def fehlmenge(bestand, mindestbestand):
    return mindestbestand - bestand

def pruefe_artikel(name, bestand, mindestbestand):
    if bestand < mindestbestand:
        menge = fehlmenge(bestand, mindestbestand)
        print(f"{name}: {menge} Stueck nachbestellen")
    else:
        print(f"{name}: ausreichend")


# ---------------------------------------------------
# Schritt 1: Eine Datei lesen
# Mit open() oeffnest du eine Datei, mit read() liest du ihren ganzen Text,
# mit close() machst du sie wieder zu.
#
# Beispiel:
# datei = open("beispiel.txt", encoding="utf-8")
# text = datei.read()
# datei.close()
# print(text)
#
# Aufgabe 1: Lies die Datei "lager.csv" genauso und gib den Text aus.
#            Oeffne dafuer am besten auch lager.csv in VS Code und schau sie dir an.

datei = open("lager.csv", encoding="utf-8")
text = datei.read()
datei.close()
print(text)

#
# Erwartete Ausgabe:
# artikel,bestand,mindestbestand,lieferant
# Schrauben M8,120,100,Schmidt GmbH
# Muttern M8,45,100,Schmidt GmbH
# Unterlegscheiben,300,150,Bauer KG
# Dichtungen,80,100,Bauer KG
# Bolzen,15,100,Mueller AG
# Federn,60,50,Mueller AG
# Kabelbinder,500,200,Schmidt GmbH
# Duebel,35,80,Bauer KG



# ---------------------------------------------------
# Schritt 2: Den Text in Zeilen teilen
# Mit splitlines() wird aus dem langen Text eine Liste. Jede Zeile ist ein Eintrag.
#
# Beispiel:
# zeilen = text.splitlines()
#
# Aufgabe 2: Teile den Text aus Schritt 1 in Zeilen.
#            Gib danach aus, wie viele Zeilen es sind (len), und die allererste Zeile.

zeilen = text.splitlines()
print(len(zeilen))
print(zeilen)
#
# Erwartete Ausgabe:
# 9
# artikel,bestand,mindestbestand,lieferant
#
# Frage zum Nachdenken: Warum sind es 9 Zeilen, obwohl nur 8 Artikel in der Datei stehen?



# ---------------------------------------------------
# Schritt 3: Eine Zeile in ihre Werte zerlegen
# Mit split(",") schneidest du einen Text an jedem Komma auseinander.
#
# Beispiel:
# "rot,gelb,blau".split(",")    ergibt    ['rot', 'gelb', 'blau']
#
# Wichtig: Alles, was aus einer Datei kommt, ist Text, auch Zahlen.
# Mit int() machst du aus dem Text eine Zahl.
#
# Aufgabe 3: Nimm die zweite Zeile (Nummer 1, die erste ist die Kopfzeile)
#            und zerlege sie in eine Liste "teile". Gib aus:
#            - die Liste teile
#            - teile[1] + "5"          (Text plus Text)
#            - int(teile[1]) + 5       (Zahl plus Zahl)

teile = zeilen[1].split(",")
print(teile)
print(teile[1] + "5")
print(int(teile[1]) + 5)

#
# Erwartete Ausgabe:
# ['Schrauben M8', '120', '100', 'Schmidt GmbH']
# 1205
# 125



# ---------------------------------------------------
# Schritt 4: Alle Datenzeilen durchlaufen
# Die erste Zeile ist die Kopfzeile mit den Namen der Spalten. Die willst du ueberspringen.
# range kann auch zwei Zahlen: range(1, 4) zaehlt 1, 2, 3.
# Mit range(1, len(zeilen)) startest du also bei Zeile 1 statt bei 0.
#
# Aufgabe 4: Laufe mit einer Schleife durch alle Datenzeilen, zerlege jede Zeile mit split
#            und gib fuer jeden Artikel eine Zeile aus: Name: Bestand Stueck

for i in range(1, len(zeilen)):
    teile = zeilen[i].split(",")
    print(f"{teile[0]}: {teile[1]} Stueck")

#
# Erwartete Ausgabe:
# Schrauben M8: 120 Stueck
# Muttern M8: 45 Stueck
# Unterlegscheiben: 300 Stueck
# Dichtungen: 80 Stueck
# Bolzen: 15 Stueck
# Federn: 60 Stueck
# Kabelbinder: 500 Stueck
# Duebel: 35 Stueck



# ---------------------------------------------------
# Schritt 5 (Hauptaufgabe): Die Lagerpruefung mit Daten aus der Datei
# Jetzt hat jeder Artikel seinen eigenen Mindestbestand (dritter Wert in der Zeile).
# Rufe in der Schleife fuer jeden Artikel deine Funktion pruefe_artikel auf.
# Achtung: Bestand und Mindestbestand muessen Zahlen sein, nicht Text.

for i in range(1, len(zeilen)):
    teile = zeilen[i].split(",")
    name = teile[0]
    bestand = int(teile[1])
    mindestbestand = int(teile[2])
    pruefe_artikel(name, bestand, mindestbestand)


#
# Erwartete Ausgabe:
# Schrauben M8: ausreichend
# Muttern M8: 55 Stueck nachbestellen
# Unterlegscheiben: ausreichend
# Dichtungen: 20 Stueck nachbestellen
# Bolzen: 85 Stueck nachbestellen
# Federn: ausreichend
# Kabelbinder: ausreichend
# Duebel: 45 Stueck nachbestellen



# ---------------------------------------------------
# Schritt 6 (Bonus): Gesamtbestand je Lieferant
# Wie viel Ware liegt insgesamt von jedem Lieferanten im Lager?
# Dafuer bietet sich ein Dictionary an: Lieferant als Schluessel, Summe als Wert.
# Mit "in" fragst du, ob es einen Schluessel schon gibt:
#
# if lieferant in summen:
#     ...       (Schluessel gibt es schon: Wert erhoehen)
# else:
#     ...       (Schluessel ist neu: Paar anlegen)
#
# Aufgabe 6: Baue das Dictionary "summen" in einer Schleife auf (Lieferant ist der vierte Wert)
#            und gib danach jeden Lieferanten mit seiner Summe aus.

summen = {}
for i in range(1, len(zeilen)):
    teile = zeilen[i].split(",")
    bestand = int(teile[1])
    lieferant = teile[3]
    if lieferant in summen:
        summen[lieferant] = summen[lieferant] + bestand
    else:
        summen[lieferant] = bestand
print(summen)

#
# Erwartete Ausgabe:
# Schmidt GmbH: 665
# Bauer KG: 415
# Mueller AG: 75
#
# Merke: Genau diese Auswertung macht pandas spaeter mit einer einzigen Zeile.
