# ce sont les objets qui peuvent tuer le main character

# des épines 
# des perso tueurs mouvants ( certains qui vont de haut en bas, d'autres de bas en haut)

import pygame


class obstacle_sommet:

  def __init__(self, sommets, couleur=(250, 0, 0), degats=1):
    self.sommets = sommets
    self.couleur = couleur
    self.degats = degats
    self.a_touche = False

    xs = [p[0] for p in sommets]
    ys = [p[1] for p in sommets]
    self.rect = pygame.Rect(
        min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    )

  def verifier_collision(self, balle):
    for s in self.sommets:
        if pygame.Vector2(s).distance_to(balle.position) < balle.rayon:
            return True
    return False
  

  def dessiner(self, ecran, camera):
    pygame.draw.polygon(
        ecran, self.couleur, camera.appliquer_sommets(self.sommets)
    )