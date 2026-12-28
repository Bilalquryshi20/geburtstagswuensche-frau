"""Kurze, freundliche Geburtstagswünsche für Frauen auf Deutsch, nach Anlass sortiert (Freundin, Mama, Kollegin, runder Geburtstag).

Homepage: https://geburtstagswuenschefrau.de/
"""
WUENSCHE = {
 "freundin": ["Alles Liebe zum Geburtstag! Schön, dass es dich gibt.",
              "Auf dich, auf uns und auf ein neues Lebensjahr voller schöner Momente!"],
 "mama": ["Liebe Mama, danke für alles. Ich wünsche dir Gesundheit, Glück und viele frohe Stunden.",
          "Für die beste Mama der Welt: Alles Gute zum Geburtstag!"],
 "kollegin": ["Herzlichen Glückwunsch zum Geburtstag und einen schönen Tag mit allem, was dir Freude macht.",
              "Alles Gute zum Geburtstag! Danke für die tolle Zusammenarbeit."],
 "rund": ["Herzlichen Glückwunsch zum runden Geburtstag! Auf viele weitere gute Jahre.",
          "Ein neues Jahrzehnt beginnt: Alles Liebe und viel Freude dabei!"],
}

def anlaesse():
    """Liste der Anlässe."""
    return list(WUENSCHE)

def wuensche(anlass="freundin"):
    """Alle Wünsche für einen Anlass."""
    return list(WUENSCHE[anlass])

def zufall(anlass=None):
    """Ein zufälliger Wunsch, optional für einen Anlass."""
    import random
    pool = WUENSCHE[anlass] if anlass else [w for l in WUENSCHE.values() for w in l]
    return random.choice(pool)
