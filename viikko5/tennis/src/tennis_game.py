MIN_POINTS_TO_WIN = 4
POINTS_DIFF_TO_WIN = 2

class TennisGame:
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        self.score = {player1: 0, player2: 0}

    def won_point(self, player):
        if player not in self.score:
            raise ValueError(f"Unknown player: {player}")
        self.score[player] += 1

    def win_or_advantage(self):
        score1, score2 = self.score[self.player1], self.score[self.player2]

        if score1 < MIN_POINTS_TO_WIN and score2 < MIN_POINTS_TO_WIN:
            return
        if score1 - score2 >= POINTS_DIFF_TO_WIN:
            return f"Win for {self.player1}"
        if score2 - score1 >= POINTS_DIFF_TO_WIN:
            return f"Win for {self.player2}"
        if score1 > score2:
            return f"Advantage {self.player1}"
        if score2 > score1:
            return f"Advantage {self.player2}"

    def is_tie(self):
        score_list = {
            0: "Love-All",
            1: "Fifteen-All",
            2: "Thirty-All",
        }

        score1 = self.score[self.player1]
        score2 = self.score[self.player2]

        if score1 != score2:
            return None

        if score1 >= 3:
            return "Deuce"

        return score_list[score1]

    def get_score_string(self):
        score_to_string = {
            0: "Love",
            1: "Fifteen",
            2: "Thirty",
            3: "Forty"
        }

        score1, score2 = self.score[self.player1], self.score[self.player2]

        return f"{score_to_string[score1]}-{score_to_string[score2]}"

    def get_score(self):
        win_or_advantage = self.win_or_advantage()
        if win_or_advantage:
            return win_or_advantage

        is_tie = self.is_tie()
        if is_tie:
            return is_tie

        return self.get_score_string()
