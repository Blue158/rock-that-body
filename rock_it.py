import sys             # For writing effect
from rich import print # For color the lines
from time import sleep # For timing

#Lyrics ("Line of the lyrics", time to be write it in seconds)

LINES = [
    ("I wanna da-", 0.06),
    ("I wanna dance in the lights", 0.05),
    ("I wanna ro-", 0.07),
    ("I wanna rock your body", 0.09),
    ("I wanna go", 0.08),
    ("I wanna go for a ride", 0.08), 
    ("Hop in the music and", 0.068),
    ("Rock your body", 0.085),
    ("Rock that body", 0.073),
    ("come on, come on", 0.045),
    ("Rock that body", 0.058),
    ("Rock your body", 0.038),
    ("Rock that body", 0.050),
    ("come on, come on", 0.035),
    ("Rock that body", 0.083),
]

# Time delays for each line (LINE_DELAYS length must coincide with LINES length)
LINE_DELAYS = [0.2, 1, 0.2, 1, 0.2, 1, 0.8, 0.2, 0.5, 0.18, 0.2, 1, 0.2, 0.2, 0.2]

# Here comes the magic:
def rock_it():
    if len(LINES) != len(LINE_DELAYS):
        print(f"[red]WARNING:[/red] LINES ({len(LINES)}) and LINE_DELAYS ({len(LINE_DELAYS)}) do not match.")
    for i, (line, char_delay) in enumerate(LINES):
        
        for ch in line:
            print(f"[yellow]{ch}[/yellow]", end="") # f"[color]text[/color]" sets the color of the lyrics
            sys.stdout.flush()
            sleep(char_delay)
        print()  

        
        if i < len(LINE_DELAYS):
            sleep(LINE_DELAYS[i])

# Start the function once you start the script
if __name__ == "__main__":
    rock_it()
