class Tuomari:
    VOITTORAJAN = 3
    VOITTOERO = 2

    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
            self.ekan_pisteet = self.ekan_pisteet + 1
            self.tokan_pisteet = self.tokan_pisteet + 1
            return "tasapeli"
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
            return "eka"
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1
            return "toka"

    def peli_loppunut(self):
        ero = abs(self.ekan_pisteet-self.tokan_pisteet)
        return ero >= self.VOITTOERO and (self.ekan_pisteet >= self.VOITTORAJAN or self.tokan_pisteet >= self.VOITTORAJAN)

    def voittaja(self):
        if self.ekan_pisteet > self.tokan_pisteet:
            return "eka"
        elif self.tokan_pisteet > self.ekan_pisteet:
            return "toka"
        else:
            return None

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi, jolla tarkastaa voittaako eka tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s":
            return True
        elif eka == "s" and toka == "p":
            return True
        elif eka == "p" and toka == "k":
            return True

        return False
