
from enum import Enum


class GameStatus(Enum):
    ONGOING = 1
    LOSE = 2
    WIN = 3


class SaveTheCow:

    def __init__(self, secret_word):
        self.secret_word = secret_word
        self.remaining_guesses = 9
        self.failed_guesses = 0
        self.guessed_letters = set()
        self.status = GameStatus.ONGOING

    def guess(self, letter):

        if self.status != GameStatus.ONGOING:
            raise ValueError("You cannot guess after the game is over.")

        if letter in self.guessed_letters:
            self.failed_guesses += 1
        else:
            self.guessed_letters.add(letter)

            if letter not in self.secret_word:
                self.failed_guesses += 1

        self.remaining_guesses = max(0, 9 - self.failed_guesses)

        if all(letter in self.guessed_letters for letter in self.secret_word):
            self.status = GameStatus.WIN

        elif self.failed_guesses >= 10:
            self.status = GameStatus.LOSE

    def get_masked_word(self):
        return "".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.secret_word
        )

    def get_status(self):
        return self.status
