"""
Programme Snake - Ma version personnalisée
Basé sur le TP NSI Snake avec mes propres modifications
"""
from tkinter import *
from tkinter import font as tkfont
from random import randint

# Fenetre principale
tk = Tk()
tk.title("Snake")

# --- Constantes du jeu ---
TAILLE = 500
PAS = 20
VITESSE_DEPART = 130  # ms entre chaque frame
VITESSE_MIN = 50      # vitesse max (ms minimum)

# Score et meilleur score
score = 0
meilleur_score = 0

# Direction de depart
direction = 'up'


def right(event):
    global direction
    # on peut pas aller a droite si on va deja a gauche
    if direction != 'left':
        direction = 'right'

def left(event):
    global direction
    if direction != 'right':
        direction = 'left'

def down(event):
    global direction
    if direction != 'up':
        direction = 'down'

def up(event):
    global direction
    if direction != 'down':
        direction = 'up'


def dessiner_grille():
    # petite grille en fond pour que ce soit plus joli
    for i in range(0, TAILLE, PAS):
        can.create_line(i, 0, i, TAILLE, fill='#111111')
        can.create_line(0, i, TAILLE, i, fill='#111111')


def computeNextFrame(numFrame, coordonnee, objet, vitesse):
    global direction, score, meilleur_score

    numFrame = numFrame + 1

    # Effacer le canevas
    can.delete('all')

    # grille de fond
    dessiner_grille()

    # Propagation des noeuds (chaque noeud prend la place du precedent)
    for n in range(len(coordonnee) - 1, 0, -1):
        coordonnee[n][0] = coordonnee[n-1][0]
        coordonnee[n][1] = coordonnee[n-1][1]

    # Deplacer la tete selon la direction
    if direction == 'right':
        coordonnee[0][0] += PAS
        if coordonnee[0][0] >= TAILLE:
            coordonnee[0][0] = 0
    if direction == 'left':
        coordonnee[0][0] -= PAS
        if coordonnee[0][0] < 0:
            coordonnee[0][0] = TAILLE - PAS
    if direction == 'up':
        coordonnee[0][1] -= PAS
        if coordonnee[0][1] < 0:
            coordonnee[0][1] = TAILLE - PAS
    if direction == 'down':
        coordonnee[0][1] += PAS
        if coordonnee[0][1] >= TAILLE:
            coordonnee[0][1] = 0

    # Dessin de la tete (carré avec bord jaune)
    can.create_rectangle(
        coordonnee[0][0], coordonnee[0][1],
        coordonnee[0][0] + PAS, coordonnee[0][1] + PAS,
        outline='yellow', fill='#00cc44'
    )
    # yeux de la tete selon la direction
    if direction == 'right':
        can.create_oval(coordonnee[0][0]+13, coordonnee[0][1]+3,
                        coordonnee[0][0]+18, coordonnee[0][1]+8, fill='black')
        can.create_oval(coordonnee[0][0]+13, coordonnee[0][1]+12,
                        coordonnee[0][0]+18, coordonnee[0][1]+17, fill='black')
    elif direction == 'left':
        can.create_oval(coordonnee[0][0]+2, coordonnee[0][1]+3,
                        coordonnee[0][0]+7, coordonnee[0][1]+8, fill='black')
        can.create_oval(coordonnee[0][0]+2, coordonnee[0][1]+12,
                        coordonnee[0][0]+7, coordonnee[0][1]+17, fill='black')
    elif direction == 'up':
        can.create_oval(coordonnee[0][0]+3, coordonnee[0][1]+2,
                        coordonnee[0][0]+8, coordonnee[0][1]+7, fill='black')
        can.create_oval(coordonnee[0][0]+12, coordonnee[0][1]+2,
                        coordonnee[0][0]+17, coordonnee[0][1]+7, fill='black')
    elif direction == 'down':
        can.create_oval(coordonnee[0][0]+3, coordonnee[0][1]+13,
                        coordonnee[0][0]+8, coordonnee[0][1]+18, fill='black')
        can.create_oval(coordonnee[0][0]+12, coordonnee[0][1]+13,
                        coordonnee[0][0]+17, coordonnee[0][1]+18, fill='black')

    # Dessin des noeuds du serpent
    for n in range(1, len(coordonnee)):
        if n % 2 == 0:
            couleur_fill = '#009933'
            couleur_bord = '#00ff55'
        else:
            couleur_fill = '#007722'
            couleur_bord = '#00cc44'
        can.create_rectangle(
            coordonnee[n][0], coordonnee[n][1],
            coordonnee[n][0] + PAS, coordonnee[n][1] + PAS,
            outline=couleur_bord, fill=couleur_fill
        )

    # Dessiner les objets (pomme verte et pomme piege rouge)
    for p in range(len(objet)):
        if objet[p][2] == 0:  # pomme normale
            can.create_oval(
                objet[p][0]+2, objet[p][1]+2,
                objet[p][0]+18, objet[p][1]+18,
                outline='darkgreen', fill='#ff4444'
            )
            # petite feuille
            can.create_oval(
                objet[p][0]+8, objet[p][1]-2,
                objet[p][0]+14, objet[p][1]+4,
                fill='green', outline='green'
            )
        else:  # pomme piege
            can.create_oval(
                objet[p][0]+2, objet[p][1]+2,
                objet[p][0]+18, objet[p][1]+18,
                outline='darkred', fill='#880000'
            )
            can.create_text(
                objet[p][0]+10, objet[p][1]+10,
                text='☠', fill='white'
            )

    # Affichage score en haut à gauche
    font_score = tkfont.Font(family="Courier", size=11, weight="bold")
    can.create_text(5, 5, anchor=NW,
                    text=f"Score: {score}   Best: {meilleur_score}",
                    fill='white', font=font_score)

    # Vérification contact pomme / tete
    for p in range(len(objet)):
        if coordonnee[0][0] == objet[p][0] and coordonnee[0][1] == objet[p][1]:
            if objet[p][2] == 0:
                # pomme normale : on grandit et on gagne des points
                objet[p][0] = randint(1, 23) * PAS
                objet[p][1] = randint(1, 23) * PAS
                coordonnee.append([-20, -20])
                score += 10
                if score > meilleur_score:
                    meilleur_score = score
                # on ajoute une pomme piege de temps en temps
                if len(coordonnee) % 3 == 0:
                    px = randint(1, 23) * PAS
                    py = randint(1, 23) * PAS
                    objet.append([px, py, 1])
            else:
                # pomme piege : on perd un noeud
                objet.pop(p)
                if len(coordonnee) > 2:
                    coordonnee.pop()
                    score = max(0, score - 5)
                break

    # Calcul de la vitesse (plus le serpent est long, plus c'est rapide)
    nouvelle_vitesse = max(VITESSE_MIN, VITESSE_DEPART - len(coordonnee) * 3)

    # Vérification game over (tete touche un noeud)
    game_over = False
    for n in range(1, len(coordonnee)):
        if coordonnee[0][0] == coordonnee[n][0] and coordonnee[0][1] == coordonnee[n][1]:
            game_over = True

    if game_over:
        font_go = tkfont.Font(family="Helvetica", size=30, weight="bold")
        font_petit = tkfont.Font(family="Helvetica", size=13)
        # fond semi transparent
        can.create_rectangle(100, 170, 400, 330, fill='#222222', outline='#ff4444', width=3)
        can.create_text(250, 210, text="GAME OVER", fill='#ff4444', font=font_go)
        can.create_text(250, 260, text=f"Score final : {score}", fill='white', font=font_petit)
        can.create_text(250, 290, text="Appuie sur R pour rejouer", fill='#aaaaaa', font=font_petit)
        tk.bind('<r>', lambda e: rejouer())
    else:
        tk.after(nouvelle_vitesse, lambda: computeNextFrame(numFrame, coordonnee, objet, nouvelle_vitesse))


def rejouer():
    global score, direction
    score = 0
    direction = 'up'
    coordonnee = [[200, 200], [200, 220], [200, 240], [220, 240]]
    objet = [[randint(1, 23) * PAS, randint(1, 23) * PAS, 0]]
    computeNextFrame(0, coordonnee, objet, VITESSE_DEPART)


if __name__ == "__main__":
    can = Canvas(tk, width=TAILLE, height=TAILLE, bg='#0a0a0a')
    can.pack()

    direction = 'up'

    coordonnee = [[200, 200], [200, 220], [200, 240], [220, 240]]
    objet = []

    x = randint(1, 23)
    y = randint(1, 23)
    objet.append([x * PAS, y * PAS, 0])

    computeNextFrame(0, coordonnee, objet, VITESSE_DEPART)

    # Touches de direction (zqsd)
    tk.bind('<d>', right)
    tk.bind('<q>', left)
    tk.bind('<s>', down)
    tk.bind('<z>', up)

    # Touches flechees aussi pourquoi pas
    tk.bind('<Right>', right)
    tk.bind('<Left>', left)
    tk.bind('<Down>', down)
    tk.bind('<Up>', up)

    tk.mainloop()
