import time
import os
import pyfiglet
import threading
import winsound
from rich.console import Console, Group
from rich.panel import Panel
from rich.align import Align
from rich.text import Text

ARQUIVO_WAV = r"C:\Users\Symon\consumeFinal.wav"
console = Console()

# ===== CONFIG GERAL =====
DELAY_INICIO_LETRA = 1.5
  # espera antes da primeira frase aparecer

def tocar_musica():
    winsound.PlaySound(ARQUIVO_WAV, winsound.SND_FILENAME)

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def make_banner():
    banner = pyfiglet.figlet_format("CONSUME", font="slant")
    sub = "chase atlantic"

    return Panel(
        Group(
            Align.center(Text(banner.rstrip(), style="bold red")),
            Align.center(Text(sub, style="bold magenta"))
        ),
        border_style="red",
        padding=(0, 1)
    )

def print_header():
    clear()
    print("\n\n\n")
    console.print(make_banner())

# =========================================================
# CADA FRASE TEM:
# ("texto", velocidade_da_digitação, pausa_depois)
# =========================================================
lyrics = [
    ("Please understand that I'm trying my hardest", 0.055, 0.5),
    ("My head's a mess, but I'm trying regardless", 0.06, 0.8),
    ("Anxiety is one hell of a problem", 0.06, 1.0),
    ("She's latching onto me, I can't resolve it", 0.055, 0.8),
    ("It's not right, it's not fair, it's not fair", 0.065, 1.5),
    ("It's not fair, it's not fair, it's not fair", 0.065, 1.8),
    ("Oh, no, no, no (don't run)", 0.080, 0.5),
]

def type_effect(text, speed, cor="white"):
    linha = ""
    for c in text:
        linha += c
        console.print(f"[{cor}]{linha}[/]", end="\r")
        time.sleep(speed)
    console.print(f"[bold {cor}]{text}[/]")

def transicao_notas():
    frames = [
        ["♪   ♫   ♬   ♬    ♬   ♬   ♫   ♪"],
        ["  ♪   ♫   ♬   ♬    ♬   ♬   ♫  ♪"],
        ["    ♪   ♫   ♬   ♬    ♬   ♬   ♫   ♪"],
        ["      ♪   ♫   ♬   1000-7   ♬   ♫   ♪"],
        ["        ♪   ♫   ♬   ♬    ♬   ♬   ♫  ♪"],
        ["          ♪   ♫   ♬   1000-7   ♬   ♫   ♪"],
        ["            ♪   ♫   ♬   ♬    ♬   ♬   ♫  ♪"],
    ]

    VELOCIDADE_TRANSICAO = 0.20

    for frame in frames:
        print_header()
        console.print()
        for linha in frame:
            console.print(f"[bold red]{linha}[/]", justify="center")
        time.sleep(VELOCIDADE_TRANSICAO)

def sing():
    for i, (texto, velocidade, pausa) in enumerate(lyrics):
        if not texto.strip():
            continue

        type_effect(texto, velocidade)
        time.sleep(pausa)

        if i == 5:
            transicao_notas()
            clear()
            print("")
            console.print(make_banner())
            console.print()

print_header()
threading.Thread(target=tocar_musica, daemon=True).start()

time.sleep(DELAY_INICIO_LETRA)

sing()

input("\n\nPressione Enter para sair...")
winsound.PlaySound(None, winsound.SND_PURGE)