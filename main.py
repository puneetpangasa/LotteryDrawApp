from games.powerball import PowerballGame
from games.megamillion import MegaMillionGame

def main():
    print("Welcome to the Lottery Project!")
    print("1. Powerball Game")
    print("2. Mega Millions Game")
    choice = input("Choose a game (1 or 2): ")
    if choice == "1":
        game = PowerballGame()
        game.play()
    elif choice == "2":
        game = MegaMillionGame()
        game.play()
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()
