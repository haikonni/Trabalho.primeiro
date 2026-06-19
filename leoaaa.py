# pip install pyfiglet
import os
import sys
import time
import pyfiglet

VERDE = "\033[92m"
CIANO = "\033[96m"
AMARELO = "\033[93m"
BRANCO = "\033[97m"
RESET = "\033[0m"

os.system('cls' if os.name == 'nt' else 'clear')
titulo = pyfiglet.figlet_format("LEANDRO VOCE E FODA")
print(VERDE + titulo + RESET)

def digitar_na_tela(texto, velocidade=0.04):
    for caractere in texto:
        sys.stdout.write(caractere)
        sys.stdout.flush()
        time.sleep(velocidade)
    print()

print(CIANO + "==========================================================" + RESET)
time.sleep(0.5)

texto_leandro =(
    "Leandro, você é um professor muito da hora, muito divertido!\n"
    "Gosta demais de interagir com os alunos e você é uma pessoa\n"
    "incrível que tem um futuro muito bom pela frente.\n\n"
    "Quero que você me ensine muito ainda. Quero aprender com você.\n"
    "Eu já disse que eu sou sua versão 2.0 kkk Eu pretendo ficar\n"
    "melhor que você em muita coisa e, mano... você é um cara foda!!.\n"
    "Na moral, na minha opinião, não tem como!"
)

digitar_na_tela(BRANCO + texto_leandro + RESET, 0.05)

print(CIANO + "================================================================" + RESET)
