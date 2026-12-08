# ce sont les objets qui peuvent tuer le main character

# des épines 
# des perso tueurs mouvants ( certains qui vont de haut en bas, d'autres de bas en haut)
"""La partie obstacle_sommet est réalisée par Bacary. La partie vérifier_collision est réalisée par Jean Jacques """
import pygame


class PIC:

  def __init__(self, sommets, couleur=(250, 0, 0), degats=1):
    self.sommets = [pygame.Vector2(s) for s in sommets] 
    self.couleur = couleur
    self.degats = degats
    self.a_touche = False


    xs = [p[0] for p in sommets]
    ys = [p[1] for p in sommets]
    self.rect = pygame.Rect(
        min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    )

  def verifier_collision(self, balle):
      """True si la balle touche l'un des 3 côtés du triangle."""
      for i in range(3):
          # Les deux extrémités du côté numéro i 
          a = self.sommets[i]
          b = self.sommets[(i + 1) % 3]      # le % 3 renvoie le dernier sommet au premier

          # Le côté, et sa longueur 
          ab = b - a
          longueur = ab.length()

          # Le vecteur de a vers le centre de la balle
          ac = balle.position - a

          #  d = distance  de a, au projeté du centre de la balle
          d = ac.dot(ab) / longueur

          # 5. Le point du côté le plus proche de la balle
          if d <= 0:
              point = a                       # la balle est avant a : le plus proche est a
          elif d >= longueur:
              point = b                       # la balle est après b : le plus proche est b
          else:
              point = a + ab * d / longueur   # en face du côté : on avance de d pixels depuis a

          # 6. Si ce point est plus près que le rayon, la balle touche le côté
          if balle.position.distance_to(point) < balle.rayon:
              return True

      # 7. Les 3 côtés ont été testés, aucun contact
      return False
    

  def dessiner(self, ecran, camera):
    pygame.draw.polygon(
        ecran, self.couleur, camera.poligones(self.sommets)
    )