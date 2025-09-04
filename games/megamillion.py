import random

class MegaMillionGame:
    def __init__(self):
        self.standard_numbers = []
        self.megaball_number = None

    def get_user_numbers(self):
        print("Pick 5 unique numbers between 1 and 70:")
        while len(self.standard_numbers) < 5:
            try:
                num = int(input(f"Enter number {len(self.standard_numbers)+1}: "))
                if num < 1 or num > 70 or num in self.standard_numbers:
                    print("Invalid or duplicate number. Try again.")
                else:
                    self.standard_numbers.append(num)
            except ValueError:
                print("Please enter a valid integer.")
        while True:
            try:
                num = int(input("Pick your Mega Ball number (1-24): "))
                if num < 1 or num > 24:
                    print("Invalid number. Try again.")
                else:
                    self.megaball_number = num
                    break
            except ValueError:
                print("Please enter a valid integer.")

    def draw_numbers(self):
        winning_numbers = random.sample(range(1, 71), 5)
        megaball = random.randint(1, 24)
        return winning_numbers, megaball

    def check_prize(self, user_numbers, user_megaball, winning_numbers, winning_megaball):
        match_count = len(set(user_numbers) & set(winning_numbers))
        megaball_match = user_megaball == winning_megaball
        print(f"Your numbers: {sorted(user_numbers)} + Mega Ball: {user_megaball}")
        print(f"Winning numbers: {sorted(winning_numbers)} + Mega Ball: {winning_megaball}")
        print(f"Matched {match_count} numbers{' and Mega Ball' if megaball_match else ''}.")
        # Prize logic can be expanded here

    def play(self):
        self.get_user_numbers()
        winning_numbers, winning_megaball = self.draw_numbers()
        self.check_prize(self.standard_numbers, self.megaball_number, winning_numbers, winning_megaball)
