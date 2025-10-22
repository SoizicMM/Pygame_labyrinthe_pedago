### ETAPE1 ###
import pygame, sys
from pygame.locals import QUIT

### ETAPE1 ###
pygame.init()

### ETAPE1 ###
largeur, hauteur = 400 , 400
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption('Mon labyrinthe !')


### ETAPE1 ###
# Définition des couleurs
# La fenetre, les murs, le joueur, le point d'arrivée
gris = "#A0BDD6"
blanc = "#ffffff"
vert = "#C1FFA0"
rouge = "#FFA0B9"

### ETAPE2 ###
# Dimensions des cellules 
# C'est un carré de 40 pixels sur 40
# On pourra donc s'en servir autant pour la largeur que la hauteur
cellule = 40

### ETAPE2 ###
# Position des murs
murs = [(3, 1), (3, 2), (2, 3), (3, 3), (4, 3), (5, 3)]

### ETAPE3 ###
# Coordonnées du joueur
joueur_position_x = cellule // 1
joueur_position_y = cellule // 1

### ETAPE4 ###
# Police de texte
font = pygame.font.Font(None, 36)

### ETAPE5 ###
# Coordonnées du point d'arrivée
# //2 -> divise la taille d'une cellule par 2. Cela positionne l'arrivée une demi-cellule avant le bord de la fenêtre.
arrivee_x = largeur - cellule // 2
arrivee_y = hauteur - cellule // 2



### ETAPE1 ###
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        ### ETAPE3 ###
        # Déplacement du joueur
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                if joueur_position_x > cellule // 2:
                    joueur_position_x -= cellule
            elif event.key == pygame.K_RIGHT:
                if joueur_position_x < largeur - cellule // 2:
                    joueur_position_x += cellule
            elif event.key == pygame.K_UP:
                if joueur_position_y > cellule // 2:
                    joueur_position_y -= cellule
            elif event.key == pygame.K_DOWN:
                if joueur_position_y < hauteur - cellule // 2:
                    joueur_position_y += cellule

    ### ETAPE4 ###
    # Vérifier si la position actuelle du joueur correspond à un mur
    if (joueur_position_x // cellule, joueur_position_y // cellule) in murs:
        # Créer un texte "GAME OVER" avec la police définie
        game_over_text = font.render("GAME OVER", True, rouge)
        # Dessiner ce texte au centre de la fenêtre
        fenetre.blit(game_over_text, (largeur // 2 - game_over_text.get_width() // 2, hauteur // 2))
        # Mettre à jour l'affichage pour montrer le texte "GAME OVER"
        pygame.display.update()
        # Attendre 2000 millisecondes (2 secondes) avant de fermer le jeu
        pygame.time.wait(2000)
        # Quitter Pygame proprement
        pygame.quit()
        # Fermer le programme
        sys.exit()


    ### ETAPE5 ###
    # Vérification de l'arrivée
    if joueur_position_x - arrivee_x > -40 and joueur_position_y - arrivee_y > -40:
        victoire_text = font.render("VICTOIRE", True, vert)
        fenetre.blit(victoire_text, (largeur // 2 - victoire_text.get_width() // 2, hauteur // 2))
        pygame.display.update()
        pygame.time.wait(2000)      
        pygame.quit()
        sys.exit()

    ### ETAPE1 ###
    # Affiche la fenetre avec notre couleur de fond
    fenetre.fill(gris)

    ### ETAPE2 ###
    # Dessiner les murs
    for mur in murs:
        pygame.draw.rect(
            fenetre, blanc,
            (mur[0] * cellule, mur[1] * cellule, cellule, cellule))

    ### ETAPE3 ###
    # Dessiner le joueur
    pygame.draw.rect(fenetre, vert, (joueur_position_x, joueur_position_y, cellule, cellule))

    ### ETAPE5 ###
    # Dessiner le point d'arrivée
    pygame.draw.rect(fenetre, rouge,
                     (arrivee_x - cellule // 2, arrivee_y - cellule // 2,
                      cellule, cellule))


    ### ETAPE1 ###
    pygame.display.update()