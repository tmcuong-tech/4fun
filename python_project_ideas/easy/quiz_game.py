from rich import print
from rich.prompt import Prompt

welcome = """
========================================
|     WELCOME TO MY COMPUTER QUIZ!     |
========================================
"""
print('[bold red]' + welcome)

from rich import print

playing = Prompt.ask("[bold blue]Do you want to play? (y/n)[/bold blue]")

if playing.lower() != 'y':
    quit()

print("[bold green]Okay! Let's play!")
score = 0

def Correct():
    print('[bold green]Correct!')

def Incorrect():
    print('[bold red]Incorrect!')

answer = Prompt.ask("[bold yellow]What does 'CPU' stand for?[/bold yellow]")
if answer.lower() == 'central processing unit':
    Correct()
    score += 1
else:
    Incorrect()

answer = Prompt.ask("[bold yellow]What does 'GPU' stand for?[/bold yellow]")
if answer.lower() == 'graphics processing unit':
    Correct()
    score += 1
else:
    Incorrect()

answer = Prompt.ask("[bold yellow]What does 'RAM' stand for?[/bold yellow]")
if answer.lower() == 'random access memory':
    Correct()
    score += 1
else:
    Incorrect()

answer = Prompt.ask("[bold yellow]What does 'PSU' stand for?[/bold yellow]")
if answer.lower() == 'power supply':
    Correct()
    score += 1
else:
    Incorrect()

print('[bold green]' + "You got " + str(score) + " questions correct!")
print('[bold green]' + "You got " + str((score / 4) * 100) + "%.")