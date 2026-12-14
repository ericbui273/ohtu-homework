from tuomari import Tuomari


class KiviPaperiSakset():
    def __init__(self):
        self._tekoaly = None
        self._tuomari = None

    def pelaa(self):
        self._start_game()

        while not self._tuomari.peli_loppunut():
            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto()

            if not self._onko_ok_siirto(ekan_siirto) or not self._onko_ok_siirto(tokan_siirto):
                break

            self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(self._tuomari)
            self._after_round(ekan_siirto, tokan_siirto)

        print("Kiitos!")
        if self._tuomari.voittaja() == "eka":
            print("Ensimmäinen pelaaja voitti pelin!")
        elif self._tuomari.voittaja() == "toka":
            print("Toinen pelaaja voitti pelin!")
        elif self._tuomari.voittaja() == "tasapeli":
            print("Peli päättyi tasapeliin!")
        print(self._tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_siirto(self):
        pass

    def _start_game(self):
        pass

    def _after_round(self, ekan_siirto, tokan_siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"