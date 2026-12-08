import pygame
"""Totalement Bacary"""
class Camera:

  def __init__(self, largeur_ecran=1000, limite_gauche=0, limite_droite=None):
    self.x = 0
    self.largeur_ecran = largeur_ecran
    self.demi_largeur = largeur_ecran / 2
    self.limite_gauche = limite_gauche
    self.limite_droite = limite_droite

  def suivre(self, balle):
    """Centre la caméra sur la balle."""
    self.x = balle.position.x - self.demi_largeur

    if self.limite_gauche is not None:
      self.x = max(self.limite_gauche, self.x)
    if self.limite_droite is not None:
      self.x = min(self.limite_droite - self.largeur_ecran, self.x)

  def affichage_mobile(self, position):
    """soustraction self.x pour l'affichage mobile"""
    return (position[0] - self.x, position[1])

  def rect_decale(self, rect):
    """création d'une copie décalée"""
    return rect.move(-self.x, 0)

  def poligones(self, sommets):
    """Décalage des sommets des polygones"""
    return [(x - self.x, y) for (x, y) in sommets]