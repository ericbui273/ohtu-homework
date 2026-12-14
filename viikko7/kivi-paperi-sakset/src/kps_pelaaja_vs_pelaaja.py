from tuomari import Tuomari
from kivipaperisakset import KiviPaperiSakset

class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def _start_game(self):
        self._tuomari = Tuomari()

    def with_human(self):
        return True

    def _toisen_siirto(self):
        return input("Toisen pelaajan siirto: ")