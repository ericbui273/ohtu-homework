import os
import uuid

from flask import Flask, jsonify, redirect, render_template, request, session, url_for

from pelitehdas import PeliTehdas


MOVES = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
OPPONENTS = {
    "a": "Ihminen",
    "b": "Tekoäly",
    "c": "Parannettu tekoäly",
}
GAMES = {}


def create_app():
    app = Flask(__name__, template_folder="templates")
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "development-only-change-me")
    app.config["INSTANCE_ID"] = str(uuid.uuid4())

    def ensure_current_instance():
        if session.get("instance_id") != app.config["INSTANCE_ID"]:
            old_game_id = session.get("game_id")
            if old_game_id:
                GAMES.pop(old_game_id, None)
            session.clear()
            session["instance_id"] = app.config["INSTANCE_ID"]

    def game_id():
        ensure_current_instance()
        if "game_id" not in session:
            session["game_id"] = str(uuid.uuid4())
        return session["game_id"]

    def get_game():
        identifier = game_id()
        if identifier not in GAMES:
            GAMES[identifier] = None
        return GAMES[identifier]

    def new_game(game_type):
        game = PeliTehdas().luo_peli(game_type)
        if game is None:
            return None

        game._start_game()
        GAMES[game_id()] = game
        session["game_type"] = game_type
        session["game_over"] = False
        session.pop("winner", None)
        return game

    @app.route("/")
    def index():
        ensure_current_instance()
        game = get_game()
        game_type = session.get("game_type")
        tuomari = game._tuomari if game is not None else None
        return render_template(
            "index.html",
            game_type=game_type,
            opponent=OPPONENTS.get(game_type),
            moves=MOVES,
            tuomari=tuomari,
            game_over=session.get("game_over", False),
            winner=session.get("winner"),
            result=session.pop("result", None),
        )

    @app.route("/start", methods=["POST"])
    def start():
        ensure_current_instance()
        game_type = request.form.get("game_type", "a")
        if game_type not in ("a", "b", "c"):
            game_type = "a"
        new_game(game_type)
        return redirect(url_for("index"))

    @app.route("/play", methods=["POST"])
    def play():
        ensure_current_instance()
        game = get_game()
        game_type = session.get("game_type")

        if game is None or game_type is None:
            return redirect(url_for("index"))

        if session.get("game_over", False):
            session["result"] = "Peli on jo päättynyt. Aloita uusi peli."
            return redirect(url_for("index"))

        first_move = request.form.get("first_move")
        if first_move not in MOVES:
            session["result"] = "Virheellinen siirto. Valitse kivi, paperi tai sakset."
            return redirect(url_for("index"))

        if game_type == "a":
            second_move = request.form.get("second_move")
            if second_move not in MOVES:
                session["result"] = "Toisen pelaajan siirto puuttuu."
                return redirect(url_for("index"))
        else:
            second_move = game._toisen_siirto()

        game._tuomari.kirjaa_siirto(first_move, second_move)

        if game_type == "c":
            game._after_round(first_move, second_move)
        elif game_type == "b":
            game._after_round(first_move, second_move)

        first_name = MOVES[first_move]
        second_name = MOVES[second_move]
        opponent = OPPONENTS[game_type]
        if first_move == second_move:
            outcome = "Tasapeli! Molemmat saavat yhden pisteen."
        elif game._tuomari._eka_voittaa(first_move, second_move):
            outcome = "Sinä voitit kierroksen!"
        else:
            outcome = f"{opponent} voitti kierroksen!"

        if game._tuomari.peli_loppunut():
            session["game_over"] = True
            if game._tuomari.voittaja() == "eka":
                session["winner"] = "Sinä"
                outcome = "Peli päättyi! Sinä voitit!"
            else:
                session["winner"] = opponent
                outcome = f"Peli päättyi! {opponent} voitti!"

        session["result"] = f"Sinä ({first_name}) vastaan {opponent} ({second_name}). {outcome}"
        return redirect(url_for("index"))

    @app.route("/reset", methods=["POST"])
    def reset_post():
        ensure_current_instance()
        identifier = session.get("game_id")
        if identifier:
            GAMES.pop(identifier, None)
        session.clear()
        return redirect(url_for("index"))

    @app.route("/health")
    def health():
        return jsonify(status="ok")

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5001"))
    app.run(host="127.0.0.1", port=port, debug=False)
