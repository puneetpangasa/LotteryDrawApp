import random

class PowerballGame:
    def __init__(self):
        self.standard_numbers = []
        self.powerball_number = None

    def get_user_numbers(self):
        print("Pick 5 unique numbers between 1 and 69:")
        while len(self.standard_numbers) < 5:
            try:
                num = int(input(f"Enter number {len(self.standard_numbers)+1}: "))
                if num < 1 or num > 69 or num in self.standard_numbers:
                    print("Invalid or duplicate number. Try again.")
                else:
                    self.standard_numbers.append(num)
            except ValueError:
                print("Please enter a valid integer.")
        while True:
            try:
                num = int(input("Pick your Powerball number (1-26): "))
                if num < 1 or num > 26:
                    print("Invalid number. Try again.")
                else:
                    self.powerball_number = num
                    break
            except ValueError:
                print("Please enter a valid integer.")

    def draw_numbers(self):
        winning_numbers = random.sample(range(1, 70), 5)
        powerball = random.randint(1, 26)
        return winning_numbers, powerball

    def check_prize(self, user_numbers, user_powerball, winning_numbers, winning_powerball):
        match_count = len(set(user_numbers) & set(winning_numbers))
        powerball_match = user_powerball == winning_powerball
        print(f"Your numbers: {sorted(user_numbers)} + Powerball: {user_powerball}")
        print(f"Winning numbers: {sorted(winning_numbers)} + Powerball: {winning_powerball}")
        print(f"Matched {match_count} numbers{' and Powerball' if powerball_match else ''}.")
        # Prize logic can be expanded here

    def play(self):
        self.get_user_numbers()
        winning_numbers, winning_powerball = self.draw_numbers()
        self.check_prize(self.standard_numbers, self.powerball_number, winning_numbers, winning_powerball)
