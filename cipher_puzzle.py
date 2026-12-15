from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Puzzle", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position")
        print("backward in the alphabet.")

    def check_answer(self, user_answer):
        if self.is_locked_out():
            return False

        user_answer = user_answer.strip().upper()
        if self.is_correct_answer(user_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False


