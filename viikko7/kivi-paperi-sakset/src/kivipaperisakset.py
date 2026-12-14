from dataclasses import dataclass

from tuomari import Tuomari


@dataclass(frozen=True)
class GameState:
    first_score: int
    second_score: int
    ties: int
    game_over: bool
    winner: str | None


@dataclass(frozen=True)
class RoundResult:
    first_move: str
    second_move: str
    outcome: str
    state: GameState


class KiviPaperiSakset():
    requires_second_move = False

    def __init__(self):
        self._tekoaly = None
        self._tuomari = None

    def start_game(self):
        self._start_game()
        return self.state

    @property
    def state(self):
        if self._tuomari is None:
            return None

        return GameState(
            first_score=self._tuomari.ekan_pisteet,
            second_score=self._tuomari.tokan_pisteet,
            ties=self._tuomari.tasapelit,
            game_over=self._tuomari.peli_loppunut(),
            winner=self._tuomari.voittaja(),
        )

    def play_round(self, first_move, second_move=None):
        if self._tuomari is None:
            raise RuntimeError("A game must be started before playing a round")
        if self._tuomari.peli_loppunut():
            raise RuntimeError("The game has already ended")
        if not self._onko_ok_siirto(first_move):
            raise ValueError("Invalid first move")

        if self.requires_second_move:
            if not self._onko_ok_siirto(second_move):
                raise ValueError("Invalid second move")
        else:
            second_move = self._toisen_siirto()

        outcome = self._tuomari.kirjaa_siirto(first_move, second_move)
        self._after_round(first_move, second_move)
        return RoundResult(first_move, second_move, outcome, self.state)

    def pelaa(self):
        self.start_game()

        while not self.state.game_over:
            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto() if self.requires_second_move else None

            if not self._onko_ok_siirto(ekan_siirto) or (
                self.requires_second_move and not self._onko_ok_siirto(tokan_siirto)
            ):
                break

            result = self.play_round(ekan_siirto, tokan_siirto)
            if not self.requires_second_move:
                print(f"Tietokone valitsi: {result.second_move}")
            print(self._format_state(result.state))

        print("Kiitos!")
        if self.state.winner == "eka":
            print("Ensimmäinen pelaaja voitti pelin!")
        elif self.state.winner == "toka":
            print("Toinen pelaaja voitti pelin!")
        elif self.state.winner == "tasapeli":
            print("Peli päättyi tasapeliin!")
        print(self._format_state(self.state))

    def _format_state(self, state):
        return f"Pelitilanne: {state.first_score} - {state.second_score}\nTasapelit: {state.ties}"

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