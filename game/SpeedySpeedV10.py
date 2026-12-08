import pygame
import os.path
import sys
import time
import random

pygame.init()

"""Variables"""

rose = (255,0,160)
blanc = (255, 255, 255)
noir = (0, 0, 0)
vert = (0,255,255)
jaune = (250,240,65)
gris =(75,75,68)
violet = (175,133,195)

cordmap=(20,9)

mort=0

touches = pygame.key.get_pressed()

compteur1=0
compteur2=0

rmap1=9999999
rmap2=9999999
rmap3=9999999
rmap4=9999999
rmap5=9999999

nmap1="Facile"
nmap2="Crazy diagonales"
nmap3="Tilted Tower"
nmap4="Cimetiere"
nmap5="Ziggy Zigzag"

running = True
victoire = False
s1=False
s2=False
menu = True
record=False
recordd=0

joueur_x, joueur_y = 800, 40

ecranf = pygame.image.load("fin.png")
ecrand = pygame.image.load("op.png")
erecord = pygame.image.load("erecord.png") 
ecranrecord = pygame.image.load("ecranrecord.png")

drum = 'drum.wav'
principal = 'principal.wav'
loin = 'loin.wav'

drum_sound = pygame.mixer.Sound(drum)
principal_sound = pygame.mixer.Sound(principal)
loin_sound = pygame.mixer.Sound(loin)


fenetre_largeur = 1600
fenetre_hauteur = 920
grille_taille = 40  

police = pygame.font.Font(None, 36)

debut = time.time()
temps_ecoule = 0

loaded = False

"""Boutons"""

boutonfin_rect = pygame.Rect(fenetre_largeur // 2 - 50, fenetre_hauteur // 4 + 200, 122, 50)

boutonrecord_rect = pygame.Rect(fenetre_largeur // 2 - 55, fenetre_hauteur // 4 + 200, 140, 50)

boutonreset_rect = pygame.Rect(fenetre_largeur // 2 + 130, fenetre_hauteur // 4 + 200, 178, 50)

brecord_rect = pygame.Rect(15 , 850,100, 40)

volet_rect = pygame.Rect(5 , 765  ,150, 150)

"""fenetre"""

fenetre = pygame.display.set_mode((fenetre_largeur, fenetre_hauteur))
pygame.display.set_caption("SpeedySpeed")

"""musiques"""

pygame.mixer.init()

drum_sound.play(loops=-1)
principal_sound.play(loops=-1)
loin_sound.play(loops=-1) 

drum_sound.set_volume(0)
principal_sound.set_volume(0)
loin_sound.set_volume(0)

"""programes"""

def save_game():
    with open("sauvegarde.txt", "w") as f:
        f.write(str(rmap1) + "\n")
        f.write(str(rmap2) + "\n")
        f.write(str(rmap3) + "\n")
        f.write(str(rmap4) + "\n")
        f.write(str(rmap5) + "\n")

def load_game():

    global rmap1
    global rmap2
    global rmap3
    global rmap4
    global rmap5

    try:
        with open("sauvegarde.txt", "r") as f:
            rmap1 = round(float(f.readline().strip()))
            rmap2 = round(float(f.readline().strip()))
            rmap3 = round(float(f.readline().strip()))
            rmap4 = round(float(f.readline().strip()))
            rmap5 = round(float(f.readline().strip()))
            
    except FileNotFoundError:
        pass

"""maps"""
                                                
labyrinthe1=[
    [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1],
    [0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1],
    [0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 1],
    [0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1],
    [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1],
    [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1],
    [1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1],
    [0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0],
    [1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0],
    [1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1],
    [1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
]

labyrinthe2=[
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0],
    [0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0],
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0],
    [0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0],
    [0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0],
    [1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1],
    [0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0],
    [0, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0],
    [1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1],
    [0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0],
    [1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0],
    [1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1],
    [1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
]
labyrinthe3=[
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0],
    [0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0],
    [1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0],
    [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1],
    [0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0],
    [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0],
    [0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1],
    [0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0],
    [0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0],
    [1, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0],
    [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1],
    [0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0],
    [1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0],
    [1, 1, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0],
]


labyrinthe4=[
    [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
    [0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0],
    [0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0],
    [1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0],
    [0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0],
    [0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0],
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1],
    [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0],
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0],
    [1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0],
    [1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1],
    [1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
]

labyrinthe5 = [
    [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0],
    [1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1],
    [1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

"""choix du labyrinthes"""

labyrintheoff = [labyrinthe1, labyrinthe2, labyrinthe3, labyrinthe4, labyrinthe5]

try:
    a = random.randint(0, len(labyrintheoff) - 1)
    labyrinthe = labyrintheoff[a]

    labyrinthe_largeur = len(labyrinthe[0]) * grille_taille
    labyrinthe_hauteur = len(labyrinthe) * grille_taille

    
except IndexError :
    print(f"Une erreur s'est produite ")


"""positions des sorties en fonction de la map"""


if labyrinthe == labyrinthe1:
    sortie1_x,sortie1_y = 360,760
    sortie2_x, sortie2_y = 1200,760

if labyrinthe == labyrinthe2:
    sortie1_x, sortie1_y = 480,840
    sortie2_x, sortie2_y = 1120,800
    
if labyrinthe == labyrinthe3:
    sortie1_x,sortie1_y = 160,640
    sortie2_x, sortie2_y = 1560,80
    
if labyrinthe == labyrinthe4:
    sortie1_x, sortie1_y = 680,480
    sortie2_x, sortie2_y = 1200,800

     
if labyrinthe == labyrinthe5:
    sortie1_x, sortie1_y = 720,880
    sortie2_x, sortie2_y = 1200,800
    
"""boucle principale"""

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
  
        
    """mouvement du joueur"""
    
    touches = pygame.key.get_pressed()
    deplacement = 1
   
    nouvelle_x = joueur_x
    nouvelle_y = joueur_y

    if touches[pygame.K_LEFT]:
        nouvelle_x -= deplacement
        nouvelle_case_x = nouvelle_x // grille_taille
        if labyrinthe[joueur_y // grille_taille][nouvelle_case_x] == 0:
            joueur_x = nouvelle_x
        else:            
            joueur_x, joueur_y = 800,40 
            mort+=1

    if touches[pygame.K_RIGHT]:
        nouvelle_x += deplacement
        nouvelle_case_x = nouvelle_x // grille_taille
        if nouvelle_x < labyrinthe_largeur and labyrinthe[joueur_y // grille_taille][nouvelle_case_x] == 0:
            joueur_x = nouvelle_x
        else:
            joueur_x, joueur_y = 800,40 
            mort+=1

    if touches[pygame.K_UP]:
        nouvelle_y -= deplacement
        nouvelle_case_y = nouvelle_y // grille_taille
        if labyrinthe[nouvelle_case_y][joueur_x // grille_taille] == 0:
            joueur_y = nouvelle_y
        else:
            joueur_x, joueur_y = 800,40 
            mort+=1

    if touches[pygame.K_DOWN]:
        nouvelle_y += deplacement
        nouvelle_case_y = nouvelle_y // grille_taille
        if nouvelle_y < labyrinthe_hauteur and labyrinthe[nouvelle_case_y][joueur_x // grille_taille] == 0:
            joueur_y = nouvelle_y
        else:
            joueur_x, joueur_y = 800,40 
            mort+=1


    if touches[pygame.K_LEFT] and touches[pygame.K_RIGHT] and touches[pygame.K_UP] and touches[pygame.K_DOWN] :
        victoire=True 


    """scene menu d'ouverture"""   

    if menu :
        drum_sound.set_volume(1)
        
        principal_sound.set_volume(0)
        loin_sound.set_volume(0)


        fenetre.blit(ecrand, (0, 0))
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            menu=False


    """scene principale"""


    if not victoire and not menu and not record :

        sauvegarde = "sauvegarde.txt"
        
        if not loaded and os.path.exists(sauvegarde):
            load_game()
            loaded = True

 
        drum_sound.set_volume(0)
        principal_sound.set_volume(1)
        loin_sound.set_volume(0)

        

        """Dessiner le labyrinthe"""
        fenetre.fill(jaune )
        for i in range(len(labyrinthe)):
            for j in range(len(labyrinthe[i])):
                if labyrinthe[i][j] == 1:
                   pygame.draw.rect(fenetre, gris, (j * grille_taille, i * grille_taille, grille_taille, grille_taille))

        """Dessiner les sorties"""
        
    
        if s1 != True :
            pygame.draw.rect(fenetre, violet, (sortie1_x, sortie1_y, grille_taille, grille_taille))

        if s2 != True  :
            pygame.draw.rect(fenetre, violet, (sortie2_x, sortie2_y, grille_taille, grille_taille))

    
        if (joueur_x // grille_taille, joueur_y // grille_taille) == (sortie1_x // grille_taille, sortie1_y // grille_taille):
            compteur1 += 1
            joueur_x, joueur_y = 800,40 

        if compteur1 > 0 : 
                s1 = True            
                pygame.draw.rect(fenetre, jaune , (sortie1_x, sortie1_y, grille_taille, grille_taille))
        
        
        if (joueur_x // grille_taille, joueur_y // grille_taille) == (sortie2_x // grille_taille, sortie2_y // grille_taille):
            compteur2 += 1
            joueur_x, joueur_y = 800,40 

        if compteur2 > 0 :        
            s2 = True                
            pygame.draw.rect(fenetre,jaune, (sortie2_x, sortie2_y, grille_taille, grille_taille))

        if s1 and s2:
            victoire = True

        """dessiner le macon """

        pygame.draw.rect(fenetre, (255, 0, 0), (joueur_x, joueur_y, grille_taille /5, grille_taille / 5))



        """affichage compteur"""
        
        pygame.draw.rect(fenetre, jaune , volet_rect)
   
        temps_ecoule = int(time.time() - debut)

        texte = police.render(str(temps_ecoule) + " secondes", True, gris)
        fenetre.blit(texte, (15, 775))
        txt = police.render("Mort: " + str(mort), True, gris)
        fenetre.blit(txt, (15, 800))


        if labyrinthe == labyrinthe1:
            if rmap1 ==  9999999 :  
                txtrm1 = police.render("record = ..." , True, gris)
            else :
                txtrm1 = police.render("record =" + str(rmap1), True, gris)
            
            txtm1 = police.render(str(nmap1), True, gris)
            
            fenetre.blit(txtm1, cordmap)
            fenetre.blit(txtrm1, (15, 825)) 
            

        if labyrinthe == labyrinthe2:
            if rmap2 ==  9999999 :  
                txtrm2 = police.render("record = ..." , True, gris)
            else :
                txtrm2 = police.render("record =" + str(rmap2), True, gris)
                          
            
            txtm2 = police.render(str(nmap2), True, gris)
           
            fenetre.blit(txtm2, cordmap)
            fenetre.blit(txtrm2, (15, 825))
    
        if labyrinthe == labyrinthe3:
            if rmap3 ==  9999999 :  
                txtrm3 = police.render("record = ..." , True, gris)
            else :
                txtrm3 = police.render("record =" + str(rmap3), True, gris)
            
           
            txtm3 = police.render(str(nmap3), True, gris)
          
            fenetre.blit(txtm3, cordmap)
            fenetre.blit(txtrm3, (15, 825))
           
        if labyrinthe == labyrinthe4:
            if rmap4 ==  9999999 :  
                txtrm4 = police.render("record = ..." , True, gris)
            else :
                txtrm4 = police.render("record =" + str(rmap4), True, gris)
            
           
            txtm4 = police.render(str(nmap4), True, gris)
       
            fenetre.blit(txtm4, cordmap)
            fenetre.blit(txtrm4, (15, 825))
           
    
        if labyrinthe == labyrinthe5:
            if rmap5 ==  9999999 :  
                txtrm5 = police.render("record = ..." , True, gris)
            else :
                txtrm5 = police.render("record =" + str(rmap5), True, gris)
            

            txtm5 = police.render(str(nmap5), True, gris)
           
            fenetre.blit(txtm5, cordmap)
            fenetre.blit(txtrm5, (15, 825))



        pygame.draw.rect(fenetre, gris , brecord_rect)
        texte_brecord = police.render("Records", True, jaune)
        fenetre.blit(texte_brecord, (15 , 858))


        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if brecord_rect.collidepoint(event.pos):
                record = True

    """scene record"""

    if record:
        
        fenetre.blit(erecord, (0, 0))
        drum_sound.set_volume(0)
        principal_sound.set_volume(0)
        loin_sound.set_volume(1)

        if rmap1 ==  9999999 : 
            texte_record1 = police.render("Record " + nmap1 + ": " + " ...", True, gris)
        else:    
            texte_record1 = police.render("Record " + nmap1 + ": " + str(rmap1)+" secondes", True, gris)
        fenetre.blit(texte_record1, (1600/2-100 , 150))
        
        if rmap2 ==  9999999 : 
            texte_record2= police.render("Record " + nmap2 + ": " + " ...", True, gris)  
        else:
            texte_record2 = police.render("Record " + nmap2 + ": " + str(rmap2)+" secondes", True, gris)
        fenetre.blit(texte_record2, (1600/2-100 , 200))
        
        if rmap3 ==  9999999 :
            texte_record3 = police.render("Record " + nmap3 + ": " + " ...", True, gris)
        else:
            texte_record3 = police.render("Record " + nmap3 + ": " + str(rmap3)+" secondes", True, gris)
        
        fenetre.blit(texte_record3, (1600/2-100 , 250))
        
        if rmap4 ==  9999999 : 
            texte_record4 = police.render("Record " + nmap4 + ": " + " ...", True, gris)
        else:
            texte_record4 = police.render("Record " + nmap4 + ": " + str(rmap4)+" secondes", True, gris)
        
        fenetre.blit(texte_record4, (1600/2-100 , 300))
        
        if rmap5 ==  9999999 :
             texte_record5 = police.render("Record " + nmap5 + ": " + " ...", True, gris)
        else:
            texte_record5 = police.render("Record " + nmap5 + ": " + str(rmap5) +" secondes", True, gris)
        
        fenetre.blit(texte_record5, (1600/2-100 , 350))

        pygame.draw.rect(fenetre, gris, boutonrecord_rect)
        texte_boutonrecord = police.render("Reprendre", True, blanc)
        fenetre.blit(texte_boutonrecord, (boutonrecord_rect.x + 10, boutonrecord_rect.y + 10)) 
        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if boutonrecord_rect.collidepoint(event.pos):
                record =False 
   
    
        pygame.draw.rect(fenetre, gris, boutonreset_rect)
        texte_boutonreset = police.render("Réinnitialiser", True, blanc)
        fenetre.blit(texte_boutonreset, (boutonreset_rect.x + 10, boutonreset_rect.y + 10))
        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if boutonreset_rect.collidepoint(event.pos):
                rmap1=9999999
                rmap2=9999999
                rmap3=9999999
                rmap4=9999999
                rmap5=9999999
                save_game()

   
    """scene victoire"""
    
    if victoire:
       
        temp = texte
        chrono = temps_ecoule

        if labyrinthe == labyrinthe1:
            if rmap1>chrono:
                rmap1=chrono
                save_game()
                
                
        if labyrinthe == labyrinthe2:
            if rmap2>chrono:
                rmap2=chrono
                save_game()
         
    
        if labyrinthe == labyrinthe3:
            if rmap3>chrono:
                rmap3=chrono
                save_game()
           
        if labyrinthe == labyrinthe4:
            if rmap4>chrono:
                rmap4=chrono
                save_game()
           
    
        if labyrinthe == labyrinthe5:
            if rmap5>chrono:
                rmap5=chrono
                save_game()

        drum_sound.set_volume(0)
        principal_sound.set_volume(0)
        loin_sound.set_volume(1)

        fenetre.blit(ecranf, (0, 0))
        fenetre.blit(temp, (fenetre_largeur // 2 - 50, fenetre_hauteur // 4))
        fenetre.blit(txt, (fenetre_largeur // 2 - 50, fenetre_hauteur // 4 + 100))

        pygame.draw.rect(fenetre, blanc, boutonfin_rect)
        texte_boutonfin = police.render("Rejouer", True, noir)
        fenetre.blit(texte_boutonfin, (boutonfin_rect.x + 10, boutonfin_rect.y + 10))

    

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if boutonfin_rect.collidepoint(event.pos):
            
                victoire = False
                s2 = False
                s1 = False
                compteur1 = 0
                compteur2 = 0
                debut = time.time()
                temps_ecoule = 0
                mort = 0
                joueur_x, joueur_y = 800, 40
                a = random.randint(0, len(labyrintheoff) - 1)
                labyrinthe = labyrintheoff[a]
                
                if labyrinthe == labyrinthe1:
                    sortie1_x,sortie1_y = 360,760
                    sortie2_x, sortie2_y = 1200,760

                if labyrinthe == labyrinthe2:
                    sortie1_x, sortie1_y = 480,840
                    sortie2_x, sortie2_y = 1120,800
    
                if labyrinthe == labyrinthe3:
                    sortie1_x,sortie1_y = 160,640
                    sortie2_x, sortie2_y = 1560,80
    
    
                if labyrinthe == labyrinthe4:
                    sortie1_x, sortie1_y = 680,480
                    sortie2_x, sortie2_y = 1200,800

     
                if labyrinthe == labyrinthe5:
                    sortie1_x, sortie1_y = 720,880
                    sortie2_x, sortie2_y = 1200,800
    

    pygame.display.update()


pygame.quit()
