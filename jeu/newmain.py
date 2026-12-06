import pygame
from balle import Balle
from bounce import Bounce
from camera import Camera
from Interface import Interface
from interfacefinjeu import Interfacefinjeu
from niveaux import GestionNiveaux

pygame.init()
screen = pygame.display.set_mode((1000, 700))
clock = pygame.time.Clock()
largeur, hauteur = 1000, 700
interface = Interface(largeur, hauteur)
interfacefinjeu = Interfacefinjeu(largeur, hauteur)
etat = "Menu principal"
police_hp = pygame.font.Font(None, 36)
police_niveau = pygame.font.Font(None, 36)

gestion_niveaux = GestionNiveaux()
balle = Balle(290 , 300)
bounce = Bounce(balle)
camera = Camera(largeur, limite_gauche=0, limite_droite=10000)

running = True
dt = 0
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

    if etat == "Menu principal":
      if interface.bouton_clique(event):
        etat = "jeu Bounce"

    elif etat == "Game Over":
      if interfacefinjeu.bouton_clique(event):
        balle = Balle(2800, 300)
        bounce = Bounce(balle)
        gestion_niveaux.reinitialiser_niveau(balle)
        camera = Camera(largeur, limite_gauche=0, limite_droite=10000 if gestion_niveaux.numero == 1 else gestion_niveaux.limite_droite_n2)
        camera.suivre(balle)
        etat = "jeu Bounce"

  if etat == "Menu principal":
    interface.dessiner(screen)

  elif etat == "jeu Bounce":
    # 1. La balle agit
    balle.arreter_horizontal()
    balle.avancer()
    balle.reculer()
    balle.sauter()
    balle.plonger()

    if gestion_niveaux.numero == 1:
      # 2. Physique puis collisions
      bounce.appliquer(balle, [], [])
      balle.mettre_a_jour(dt)
      balle.collisions(gestion_niveaux.murs_n1)
      gestion_niveaux.checkpoint_n1.verifier_activation(balle)

      # 3. Affichage
      camera.suivre(balle)

      screen.fill("skyblue")
      for mur in gestion_niveaux.murs_n1:
        mur.dessiner(screen, camera)
      gestion_niveaux.checkpoint_n1.dessiner(screen, camera)
      gestion_niveaux.portail_n1.dessiner(screen, camera)
      balle.dessiner(screen, camera)

      # Vérifier les collisions avec les pics
      for obstacle in gestion_niveaux.obstacles_n1:
        obstacle.dessiner(screen, camera)
        if obstacle.verifier_collision(balle):
          balle.perdre_hp(obstacle)

      # Passage au niveau 2
      if gestion_niveaux.portail_n1.verifier_passage(balle):
        gestion_niveaux.numero = 2
        gestion_niveaux.reinitialiser_niveau(balle)
        camera = Camera(largeur, limite_gauche=0, limite_droite=gestion_niveaux.limite_droite_n2)

    elif gestion_niveaux.numero == 2:
      bounce.appliquer(balle, [e.rect for e in gestion_niveaux.eaux_n2], [z.rect for z in gestion_niveaux.zones_sans_gravite_n2])
      balle.mettre_a_jour(dt)
      balle.collisions(gestion_niveaux.murs_n2)
      gestion_niveaux.checkpoint_n2.verifier_activation(balle)

      camera.suivre(balle)

      screen.fill("skyblue")
      for mur in gestion_niveaux.murs_n2:
        mur.dessiner(screen, camera)
      for eau in gestion_niveaux.eaux_n2:
        eau.dessiner(screen, camera)
      for zone in gestion_niveaux.zones_sans_gravite_n2:
        zone.dessiner(screen, camera)
      gestion_niveaux.checkpoint_n2.dessiner(screen, camera)

      for powerup in gestion_niveaux.powerups_n2:
        powerup.verifier_collision(balle, gestion_niveaux.murs_n2)
        rect_original = powerup.rect.copy()
        powerup.rect = camera.appliquer_rect(powerup.rect)
        powerup.dessiner(screen)
        powerup.rect = rect_original

      balle.dessiner(screen, camera)

      for obstacle in gestion_niveaux.obstacles_n2:
        obstacle.dessiner(screen, camera)
        if obstacle.verifier_collision(balle):
          balle.perdre_hp(obstacle)

    texte_hp = police_hp.render(f"HP: {balle.hp}", True, (0, 0, 0))
    screen.blit(texte_hp, (70, 20))

    texte_niv = police_niveau.render(f"Niveau {gestion_niveaux.numero}", True, (0, 0, 0))
    screen.blit(texte_niv, (850, 20))

    if balle.hp <= 0:
      etat = "Game Over"

  elif etat == "Game Over":
    interfacefinjeu.dessiner(screen)

  pygame.display.flip()
  dt = clock.tick(60) / 1000

pygame.quit()