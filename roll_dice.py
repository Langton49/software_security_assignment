import random
from rich.console import Console

console = Console()

def roll_dice():
    console.print("[bold green]Welcome to the Dice Roller![/]")
    while True:
        sides = input("How many sides should the dice have? (e.g., 6) or 'q' to quit: ")
        if sides.lower() == 'q':
            console.print("[bold red]Goodbye![/]")
            break
        if not sides.isdigit():
            console.print("[bold yellow]⚠ Please enter a number.[/]")
            continue

        sides = int(sides)
        result = random.randint(1, sides)
        console.print(f"You rolled a [bold cyan]{result}[/]!")


roll_dice()
