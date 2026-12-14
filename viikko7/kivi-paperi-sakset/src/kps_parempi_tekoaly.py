from tuomari import Tuomari
from tekoaly_parannettu import TekoalyParannettu
from kivipaperisakset import KiviPaperiSakset


class KPSParempiTekoaly(KiviPaperiSakset):

    def with_better_ai(self):
        return True

    def _toisen_siirto(self):
        return self._tekoaly.anna_siirto()

    def _start_game(self):
        self._tuomari = Tuomari()
        self._tekoaly = TekoalyParannettu(10)

    def _after_round(self, ekan_siirto, tokan_siirto):
        print(f"Tietokone valitsi: {tokan_siirto}")
        self._tekoaly.aseta_siirto(ekan_siirto)