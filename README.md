# CodeAlpha_Hangman

Hi, I am Aiman Naveed. This is my first CodeAlpha Python task.

I made a simple console Hangman game. The computer picks one word from my list of five - python, laptop, garden, school, friend - and you guess one letter at a time. Six wrong guesses and the game ends. I tested the demo myself before submitting, one wrong letter and then a win, so I know both paths work.

## Run it
```
python hangman.py
python hangman.py --demo
```
No extra libraries. Only `random`, a while loop, if-else, strings and lists - exactly the concepts in the task.

What I learned: checking a guess properly matters. Empty input, two letters, or repeating a letter should not punish the player, so I handle those first.
