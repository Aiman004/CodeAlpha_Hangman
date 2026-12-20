"""Hangman - CodeAlpha Python Task 1, by Aiman Naveed.
I kept it simple on purpose: five words, six wrong guesses, console only.
Run: python hangman.py   (demo: python hangman.py --demo)
"""
import random, sys
WORDS = ["python", "laptop", "garden", "school", "friend"]
STAGES = ["", " O ", " O\n | ", " O\n/| ", " O\n/|\\", " O\n/|\\\n/ ", " O\n/|\\\n/ \\"]
def play(word, guesses):
    shown, wrong, used = ["_"]*len(word), 0, []
    for g in guesses:
        g = g.lower()
        if len(g)!=1 or not g.isalpha() or g in used:
            print(f"Skip '{g}' - one new letter please."); continue
        used.append(g)
        if g in word:
            for i,c in enumerate(word):
                if c==g: shown[i]=g
            print(f"Good, '{g}' is there: {' '.join(shown)}")
        else:
            wrong += 1
            print(f"No '{g}'. Wrong {wrong}/6\n{STAGES[wrong]}")
        if "_" not in shown: print(f"You won! Word was {word}"); return True
        if wrong>=6: print(f"Game over. Word was {word}"); return False
    return None
if __name__=="__main__":
    if "--demo" in sys.argv:
        play("python", list("pythxnop"))  # one wrong guess, then win
    else:
        word = random.choice(WORDS)
        print("Guess the word, one letter at a time. 6 wrong = over.")
        guesses=[]
        while True:
            guesses.append(input("Letter: "))
            # replay quietly to check end state
            import io, contextlib
            buf=io.StringIO()
            with contextlib.redirect_stdout(buf): result=play(word, guesses)
            print(buf.getvalue().strip().splitlines()[-1] if buf.getvalue().strip() else "")
            if result is not None: break
