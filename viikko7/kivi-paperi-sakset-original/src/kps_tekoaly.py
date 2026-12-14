from tuomari import Tuomari
from tekoaly import Tekoaly
from kivipaperisakset import KiviPaperiSakset

class KPSTekoaly(KiviPaperiSakset):
    def _start_game(self):
        self._tekoaly = Tekoaly()
        self._tuomari = Tuomari()

    def _toisen_siirto(self):
        return self._tekoaly.anna_siirto()

    def _after_round(self, ekan_siirto, tokan_siirto):
        print(f"Tietokone valitsi: {tokan_siirto}")