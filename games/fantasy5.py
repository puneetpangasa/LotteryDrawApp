import random

class Fantasy5Game:
    def __init__(self):
        self.user_numbers = []

    def get_user_numbers(self):
        print("Pick 5 unique numbers between 1 and 39:")
        while len(self.user_numbers) < 5:
            try:
                num = int(input(f"Enter number {len(self.user_numbers)+1}: "))
                if num < 1 or num > 39 or num in self.user_numbers:
                    print("Invalid or duplicate number. Try again.")
                else:
                    self.user_numbers.append(num)
            except ValueError:
                print("Please enter a valid integer.")

    def draw_numbers(self):
        winning_numbers = random.sample(range(1, 40), 5)
        return winning_numbers

    def check_prize(self, user_numbers, winning_numbers):
        match_count = len(set(user_numbers) & set(winning_numbers))
        print(f"Your numbers: {sorted(user_numbers)}")
        print(f"Winning numbers: {sorted(winning_numbers)}")
        print(f"Matched {match_count} numbers.")
        # Prize logic can be expanded here

    def play(self):
        self.get_user_numbers()
        winning_numbers = self.draw_numbers()
        self.check_prize(self.user_numbers, winning_numbers)
