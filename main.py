from games.fantasy5 import Fantasy5Game
from games.powerball import PowerballGame
from games.megamillion import MegaMillionGame
from games.superlottoplus import SuperLottoPlusGame

def main():
    print("Welcome to the Lottery Project!")
    print("1. Powerball Game")
    print("2. Mega Millions Game")
    print("3. Super Lotto Plus Game")
    print("4. Fantasy5 Game")
    choice = input("Choose a game (1 or 2): ")
    if choice == "1":
        game = PowerballGame()
        game.play()
    elif choice == "2":
        game = MegaMillionGame()
        game.play()
    elif choice == "3":
        game = SuperLottoPlusGame()
        game.play()
    elif choice == "4":
        game = Fantasy5Game()
        game.play()
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()
