# Session 5: Dictionaries
# Bisher hatten wir zwei getrennte Listen: eine fuer die Namen, eine fuer die Bestaende.
# Sie mussten immer gleich lang bleiben. Ein Dictionary loest das:
# Name und Bestand werden direkt zusammen gespeichert.
# Regel wie immer: Du schreibst den Code selbst unter die Aufgaben.

# Diese zwei Funktionen kennst du aus Session 4. Du brauchst sie ab Schritt 5.
# Sie sind schon fertig, du musst hier nichts aendern.
def fehlmenge(bestand, mindestbestand):
    return mindestbestand - bestand

def pruefe_artikel(name, bestand, mindestbestand):
    if bestand < mindestbestand:
        menge = fehlmenge(bestand, mindestbestand)
        print(f"{name}: {menge} Stueck nachbestellen")
    else:
        print(f"{name}: ausreichend")


# ---------------------------------------------------
# Schritt 1: Ein Dictionary anlegen
# Ein Dictionary besteht aus Paaren. Jedes Paar hat einen Schluessel und einen Wert,
# getrennt durch einen Doppelpunkt. Die Paare stehen in geschweiften Klammern.
# Hier sind die geschweiften Klammern also KEIN f-String, sondern ein Dictionary.
#
# Beispiel:
# preise = {"Apfel": 2, "Birne": 3}
# print(preise)
#
# Ausgabe:
# {'Apfel': 2, 'Birne': 3}
#
# Aufgabe 1: Lege ein Dictionary "lager" an mit diesen fuenf Paaren
#            (Name als Schluessel, Bestand als Wert):
#            Schrauben M8: 120, Muttern M8: 45, Unterlegscheiben: 300,
#            Dichtungen: 80, Bolzen: 15
#            Gib es mit print(lager) aus.

lager = {"Schrauben M8": 120, "Muttern M8": 45, "Unterlegscheiben": 300, "Dichtungen": 80, "Bolzen": 15}
print(lager)

#
# Erwartete Ausgabe:
# {'Schrauben M8': 120, 'Muttern M8': 45, 'Unterlegscheiben': 300, 'Dichtungen': 80, 'Bolzen': 15}



# ---------------------------------------------------
# Schritt 2: Einen Wert holen
# Bei Listen holst du mit der Nummer: bestaende[1]
# Bei Dictionaries holst du mit dem Schluessel: lager["Muttern M8"]


print(lager["Dichtungen"])
print(lager["Bolzen"])


# Aufgabe 2: Gib den Bestand von "Dichtungen" aus.
#            Gib danach den Bestand von "Bolzen" aus.
#
# Erwartete Ausgabe:
# 80
# 15



# ---------------------------------------------------
# Schritt 3: Aendern und neu hinzufuegen
# Mit einem Schluessel kannst du einen Wert ueberschreiben oder ein neues Paar anlegen:
# lager["Muttern M8"] = 200      (Schluessel gibt es schon: Wert wird ueberschrieben)
# lager["Federn"] = 60           (Schluessel gibt es noch nicht: neues Paar entsteht)


#
# Aufgabe 3: Setze den Bestand von "Bolzen" auf 150.
#            Lege einen neuen Artikel "Federn" mit Bestand 60 an.
#            Gib danach das ganze Dictionary aus.


lager["Bolzen"] = 150
lager["Federn"] = 60
print(lager)

#
# Erwartete Ausgabe:
# {'Schrauben M8': 120, 'Muttern M8': 45, 'Unterlegscheiben': 300, 'Dichtungen': 80, 'Bolzen': 150, 'Federn': 60}
#
# Frage zum Nachdenken (keine Aufgabe): Warum gibt es "Bolzen" jetzt nicht doppelt?



# ---------------------------------------------------
# Schritt 4: Durch ein Dictionary laufen
# Eine for-Schleife laeuft ueber die Schluessel. Du brauchst kein range und kein i mehr.
#
# Beispiel:
# for name in lager:
#     print(name)
#
# Aufgabe 4: Laufe mit einer Schleife durch "lager" und gib fuer jeden Artikel
#            eine Zeile in dieser Form aus: Name: Bestand Stueck
#            (den Bestand holst du dir mit dem Schluessel, wie in Schritt 2)


for name in lager:
    print(f"{name}: {lager[name]} Stueck")

#
# Erwartete Ausgabe (nach Schritt 3, also mit Bolzen 150 und Federn 60):
# Schrauben M8: 120 Stueck
# Muttern M8: 45 Stueck
# Unterlegscheiben: 300 Stueck
# Dichtungen: 80 Stueck
# Bolzen: 150 Stueck
# Federn: 60 Stueck



# ---------------------------------------------------
# Schritt 5 (Hauptaufgabe): Die Lagerpruefung mit dem Dictionary
# Lege ein NEUES Dictionary "lager2" an mit den urspruenglichen fuenf Werten
# aus Schritt 1 (Bolzen wieder 15, kein Federn).
# Laufe dann mit einer Schleife durch lager2 und rufe fuer jeden Artikel
# deine Funktion pruefe_artikel auf. Der Mindestbestand ist 100.
# Die Schleife ist nur zwei Zeilen lang.

lager2 = {"Schrauben M8": 120, "Muttern M8": 45, "Unterlegscheiben": 300, "Dichtungen": 80, "Bolzen": 15}

for name in lager2:
    pruefe_artikel(name, lager2[name], 100)

#
# Erwartete Ausgabe:
# Schrauben M8: ausreichend
# Muttern M8: 55 Stueck nachbestellen
# Unterlegscheiben: ausreichend
# Dichtungen: 20 Stueck nachbestellen
# Bolzen: 85 Stueck nachbestellen



# ---------------------------------------------------
# Schritt 6 (Bonus): Das Problem aus Session 3 loesen
# Damals hast du in einer while-Schleife Artikelnamen eingegeben und die Listen
# wurden unterschiedlich lang. Mit einem Dictionary kann das nicht passieren.
#
# Aufgabe 6: Lege ein leeres Dictionary an: eingaben = {}
#            Frage in einer while True Schleife nach einem Artikelnamen (input).
#            Bei "ende" bricht die Schleife ab (break).
#            Sonst frage nach dem Bestand (input, mit int umwandeln)
#            und speichere beides: eingaben[name] = bestand
#            Gib danach das Dictionary aus.

eingaben = {}
while True:
    name = input("Wie lautet der Artikelname?")
    if name == "ende":
        break
    bestand = int(input("wie hoch ist der Bestand?"))
    eingaben[name] = bestand

print(eingaben)
        
#
# Beispiel fuer den Ablauf (Eingaben mit >):
# Artikel: > Federn
# Bestand: > 60
# Artikel: > Bolzen
# Bestand: > 15
# Artikel: > ende
# {'Federn': 60, 'Bolzen': 15}
