# from .utils import deck
# from .game_logic import game
from game_logic.game import init_game , play_round

if __name__ == "__main__":
        new_game = init_game()
        while True:
                result = play_round(new_game["player_1"],new_game["player_2"])
                for i in result:
                        if "p1" in i["name"]:
                                new_game["player_1"] = i
                        else:
                                new_game["player_2"] = i
                if len(new_game["player_1"]["hand"]) == 0 or len(new_game["player_2"]["hand"]) == 0:
                        if len(new_game["player_1"]["won_pile"]) > len(new_game["player_2"]["won_pile"]):
                                print(f"the winner is: {new_game["player_1"]["name"]}")

                        elif len(new_game["player_1"]["won_pile"]) < len(new_game["player_2"]["won_pile"]):
                                print(f"the winner is: {new_game["player_2"]["name"]}")

                        else:
                                print("Nobody won, it was a draw.")

                        break
