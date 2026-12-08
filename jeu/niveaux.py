import pygame
from danger import PIC
from powerup import PowerUpTaille, PowerUpSoin

"""La partie mur a été réalisé par Jean, jacques. """
"""La réalisation des zones, portails a été faites par Ethan: l 34 à 94 et il a aussi fais :reinitialiser_niveau """
"""La partie class GestionNiveaux a été faite par Bacary"""
class Mur:
    def __init__(self, x, y, largeur, hauteur, rebond=0.0, couleur=(245, 140, 30)):
        self.rect = pygame.Rect(x, y, largeur, hauteur)
        self.rebond = rebond
        self.couleur = couleur

    def zoneballe(self, balle):
        proche_x = max(self.rect.left, min(balle.position.x, self.rect.right))
        proche_y = max(self.rect.top, min(balle.position.y, self.rect.bottom))
        espace = balle.position - pygame.Vector2(proche_x, proche_y)
        distance = espace.length()

        if distance >= balle.rayon:
            return None

        if distance == 0:
            return pygame.Vector2(0, -1), balle.rayon, self.rebond

        direction_opposee = espace / distance
        decalage = balle.rayon - distance
        return direction_opposee, decalage, self.rebond

    def dessiner(self, ecran, camera):
        pygame.draw.rect(ecran, self.couleur, camera.rect_decale(self.rect))
        pygame.draw.rect(ecran, (200, 100, 10), camera.rect_decale(self.rect),0 
         )


class ZoneEau:
    def __init__(self, x, y, largeur, hauteur):
        self.rect = pygame.Rect(x, y, largeur, hauteur)

    def dessiner(self, ecran, camera):
        rect_decalle = camera.rect_decale(self.rect)
        pygame.draw.rect(ecran, (30, 130, 220), rect_decalle)
        pygame.draw.rect(ecran, (120, 200, 255), rect_decalle, 2)


class ZoneSansGravite:
    def __init__(self, x, y, largeur, hauteur):
        self.rect = pygame.Rect(x, y, largeur, hauteur)

    def dessiner(self, ecran, camera):
        rect_decalle = camera.rect_decale(self.rect)
        pygame.draw.rect(ecran, (180, 220, 255), rect_decalle)
        pygame.draw.rect(ecran, (90, 160, 230), rect_decalle, 2)


class Checkpoint:
    def __init__(self, x, y, largeur=30, hauteur=100):
        self.rect = pygame.Rect(x, y, largeur, hauteur)
        self.active = False

    def verifier_activation(self, balle):
        rect_balle = pygame.Rect(
            balle.position.x - balle.rayon,
            balle.position.y - balle.rayon,
            balle.rayon * 2,
            balle.rayon * 2,
        )
        if not self.active and self.rect.colliderect(rect_balle):
            self.active = True
            balle.point_depart = pygame.Vector2(self.rect.centerx, self.rect.bottom - balle.rayon) #######---Modif---################
            print("Checkpoint activé !")

    def dessiner(self, ecran, camera):
        rect_decalle = camera.rect_decale(self.rect)
        couleur = (50, 220, 50) if self.active else (150, 150, 150)
        pygame.draw.rect(ecran, couleur, rect_decalle)
        pygame.draw.rect(ecran, (255, 255, 255), rect_decalle, 2)


class Portail:
    def __init__(self, x, y, largeur=40, hauteur=80):
        self.rect = pygame.Rect(x, y, largeur, hauteur)

    def verifier_passage(self, balle):
        rect_balle = pygame.Rect(
            balle.position.x - balle.rayon,
            balle.position.y - balle.rayon,
            balle.rayon * 2,
            balle.rayon * 2,
        )
        return self.rect.colliderect(rect_balle)

    def dessiner(self, ecran, camera):
        rect_decalle = camera.rect_decale(self.rect)
        pygame.draw.rect(ecran, (200, 50, 200), rect_decalle, border_radius=15)
        pygame.draw.rect(ecran, (255, 255, 255), rect_decalle, 3, border_radius=15)


class GestionNiveaux:
    """Classe centrale qui contient et gère tous les niveaux du jeu."""

    def __init__(self):
        self.numero = 1

        # NIVEAU 1 
        self.murs_n1 = [
            Mur(0, 0, 10000, 70),            # plafond
            Mur(0, 0, 50, 700),              # mur de gauche
            Mur(0, 350, 150, 70),            # milieu
            Mur(0, 650, 10000, 70, 0.5),     # mur du sol
            Mur(500, 600, 250, 50),          # escalier
            Mur(1000, 550, 250, 50),
            Mur(1500, 500, 250, 50),
            Mur(2000, 450, 250, 50),
            Mur(2500, 400, 500, 50),
            Mur(850, 600, 50, 50),
            Mur(3000, 600, 50, 50),
            Mur(3100, 0, 2000, 250),         # rétrécissement 1
            Mur(3100, 450, 2000, 700),
            Mur(5650, 0, 2000, 250),         # rétrécissement 2 (fin à x = 7650)
            Mur(5650, 450, 2000, 450),
            Mur(5300, 450, 150, 50),
            Mur(5225, 200, 300, 50),
        ]

        self.obstacles_n1 = [
            PIC([(2650, 400), (2675, 350), (2700, 400)]),  # triangle 1
            PIC([(2700, 400), (2725, 350), (2750, 400)]),  # triangle 2
            PIC([(4200, 450), (4225, 400), (4250, 450)]),  # triangle 3
            PIC([(4500, 450), (4525, 400), (4550, 450)]),
            PIC([(4750, 450), (4775, 400), (4800, 450)]),
            PIC([(4800, 450), (4825, 400), (4850, 450)]),
            PIC([(5200, 650), (5225, 600), (5250, 650)]),
            PIC([(5550, 650), (5575, 600), (5600, 650)]),
            PIC([(5350, 250), (5375, 300), (5400, 250)]),
        ]

        for x in range(900, 2950, 50):
            self.obstacles_n1.append(PIC([(x, 650), (x + 25, 600), (x + 50, 650)]))

        for x in range(3100, 4100, 50):
            self.obstacles_n1.append(PIC([(x, 250), (x + 25, 300), (x + 50, 250)]))

        # Checkpoint à la fin du tunnel + Portail vers le Niveau 2
        self.checkpoint_n1 = Checkpoint(3600, 350)
        self.checkpoint_n2 = Checkpoint(2950, 550)

        # NIVEAU 2 
        self.murs_n2 = [
            Mur(0, 0, 3500, 70),
            Mur(0, 0, 50, 700),
            Mur(0, 650, 1900, 70,),# mur du sol
            Mur(3450, 0, 10, 700),
            Mur(1000, 0, 500, 590),
            Mur(2900, 650, 100, 50),
        ]
        self.obstacles_n2 = [
            PIC([(450, 650), (475, 600), (500, 650)]),
            PIC([(500, 650), (525, 600), (550, 650)]),
        ]
        self.eaux_n2 = [ZoneEau(1700, 450, 200, 200)]
        self.zones_sans_gravite_n2 = [ZoneSansGravite(1900, 70, 1000, 350)]
        self.portail_n1 = Portail(5800, 350)

        self.portail_n2 = Portail(2950, 550)

        # Power-ups exclusifs au Niveau 2
        self.powerups_n2 = [
            PowerUpTaille(1600, 550, delta=10),   # Grossir (+)
            PowerUpTaille(800, 450, delta=-10),  # Rétrécir (-)
            PowerUpSoin(100, 550),              # Vie (PV)
        ]

        self.limite_droite_n2 = 3500

    def reinitialiser_niveau(self, balle):   
        balle.position = pygame.Vector2(100, 300)
        balle.point_depart = pygame.Vector2(100, 300)
        balle.vitesse = pygame.Vector2(0, 0)
        if self.numero == 1:
            self.checkpoint_n1.active = False
        elif self.numero == 2:
            self.checkpoint_n2.active = False