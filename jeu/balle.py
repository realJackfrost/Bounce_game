import pygame


class Balle:
  """La balle du joueur : elle sait agir, la boucle de jeu décide du moment"""
  """La gestion des vie et reset a été gérée par Coreentin"""
  """La physique a été gérée par Jean Jacques"""
  """Tout le reste donc l'init, les réglages, les déplacements et l'affichage c'est Bacary"""

  def __init__(self, x, y, rayon=40, couleur=(200, 30, 150), hp=3):
    self.position = pygame.Vector2(x, y)
    self.point_depart = pygame.Vector2(x, y)
    self.vitesse = pygame.Vector2(0, 0)
    self.rayon = rayon
    self.couleur = couleur
    self.est_au_sol = False
    self.hp = hp

    # Réglages
    self.vitesse_marche = 300
    self.force_saut = 500
    self.vitesse_plongeon = 700
    self.gravite = 1000

  # Déplacements de la balle 

  def horizontal(self):
    self.vitesse.x = 0

  def avancer(self):
    if pygame.key.get_pressed()[pygame.K_RIGHT]:
      self.vitesse.x += self.vitesse_marche

  def reculer(self):
    if pygame.key.get_pressed()[pygame.K_LEFT]:
      self.vitesse.x -= self.vitesse_marche

  def sauter(self):
    touches = pygame.key.get_pressed()
    if (touches[pygame.K_SPACE] or touches[pygame.K_UP]) and self.est_au_sol:
      self.vitesse.y = -self.force_saut
      self.est_au_sol = False

  def plonger(self):
    """Descendre plus vite en l'air (flèche bas)."""
    if pygame.key.get_pressed()[pygame.K_DOWN] and not self.est_au_sol:
      self.vitesse.y = max(self.vitesse.y, self.vitesse_plongeon)

  #  Physique 

  def mettre_a_jour(self, dt):
    """Gravité, puis déplacement."""
    self.vitesse.y += self.gravite * dt
    self.position += self.vitesse * dt

  def collisions(self, murs):
    """Interroge chaque mur et obéit à sa réponse."""
    self.est_au_sol = False
    for mur in murs:
      resultat = mur.zoneballe(self)

      if resultat is None:
        continue
      direction_opposee, decalage, rebond = resultat

      # 1. Se replacer au bord du mur
      self.position += direction_opposee * decalage

      # 2. Annuler (ou inverser, si rebond) la vitesse qui rentre dans le mur
      vitesse_vers_mur = self.vitesse.dot(direction_opposee)
      if vitesse_vers_mur < 0:
        self.vitesse -= (1 + rebond) * vitesse_vers_mur * direction_opposee

      # 3. Si la surface regarde vers le haut, on est posé dessus
      if direction_opposee.y < -0.5:
        self.est_au_sol = True

  # Affichage 

  def dessiner(self, ecran, camera):
    pygame.draw.circle(
        ecran, self.couleur, camera.affichage_mobile(self.position), self.rayon
    )

  #  Gestion des vies et reset

  def perdre_hp(self, obstacle_sommet):
    self.hp = max(0, self.hp - obstacle_sommet.degats)
    self.reset()

  def tomber_dans_le_vide(self, limite_y):
    if (self.position.y - self.rayon) > limite_y:
      self.hp = max(0,self.hp-1)
      self.reset()
      return True
    return False

  def reset(self):
    self.position = self.point_depart.copy()
    self.vitesse = pygame.Vector2(0, 0)
    self.est_au_sol = False