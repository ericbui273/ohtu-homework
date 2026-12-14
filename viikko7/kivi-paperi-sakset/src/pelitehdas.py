from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly

class PeliTehdas():
    def __init__(self):
        self._games = {
            "a": KPSPelaajaVsPelaaja,
            "b": KPSTekoaly,
            "c": KPSParempiTekoaly
        }

    def luo_peli(self, game_type):
        if game_type in self._games:
            return self._games[game_type]()