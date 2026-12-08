import pygame
from balle import Balle
from bounce import Bounce
from camera import Camera
from Interface import Interface
from interfacefinjeu import Interfacefinjeu
from niveaux import GestionNiveaux
from interfaceVictoire import InterfaceVictoire

pygame.init()
screen = pygame.display.set_mode((1000, 700))
clock = pygame.time.Clock()
largeur, hauteur = 1000, 700
interface = Interface(largeur, hauteur)
interfacefinjeu = Interfacefinjeu(largeur, hauteur)
interfaceVictoire = InterfaceVictoire(largeur, hauteur)
etat = "Menu principal"
police_hp = pygame.font.Font(None, 36)
police_niveau = pygame.font.Font(None, 36)

gestion_niveaux = GestionNiveaux()
balle = Balle(100, 300)
bounce = Bounce(balle)
camera = Camera(largeur, limite_gauche=0, limite_droite=10000)

"""Partie sons faites par Corentin"""
hit = pygame.mixer.Sound('assets/sons/hit.wav')
jump = pygame.mixer.Sound('assets/sons/jump.wav')

"""Volume du son"""
jump.set_volume(0.5)
hit.set_volume(0.9)


running = True
dt = 0
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

    if event.type == pygame.KEYDOWN and etat == "jeu Bounce":
      if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
        jump.play()

    if etat == "Menu principal":
      if interface.bouton_clique(event):
        etat = "jeu Bounce" #Corentin

    elif etat == "Game Over":
      if interfacefinjeu.bouton_clique(event):
        balle = Balle(6000, 300)
        bounce = Bounce(balle)
        gestion_niveaux.reinitialiser_niveau(balle)
        camera = Camera(largeur, limite_gauche=0, limite_droite=10000 if gestion_niveaux.numero == 1 else gestion_niveaux.limite_droite_n2)
        camera.suivre(balle)
        etat = "jeu Bounce" #Corentin

    elif etat == "Victoire":
      if interfaceVictoire.bouton_clique(event):
        gestion_niveaux = GestionNiveaux()
        balle = Balle(100, 300)
        bounce = Bounce(balle)
        camera = Camera(largeur, limite_gauche=0, limite_droite=10000)
        etat = "jeu Bounce"
      elif interfaceVictoire.bouton_quitter_clique(event):
        running = False

  if etat == "Menu principal":
    interface.dessiner(screen) #Corentin

  elif etat == "jeu Bounce":
    # 1. La balle agit
    balle.horizontal()
    balle.avancer()
    balle.reculer()
    balle.sauter()
    balle.plonger() #JJ

    if gestion_niveaux.numero == 1:
      # 2. Physique puis collisions
      bounce.appliquer(balle, [], [])
      balle.mettre_a_jour(dt)
      balle.collisions(gestion_niveaux.murs_n1)
      gestion_niveaux.checkpoint_n1.verifier_activation(balle) # Ethan JJ

      # 3. Affichage
      camera.suivre(balle) # Bacary

      screen.fill("skyblue")
      for mur in gestion_niveaux.murs_n1:
        mur.dessiner(screen, camera)
      gestion_niveaux.checkpoint_n1.dessiner(screen, camera)
      gestion_niveaux.portail_n1.dessiner(screen, camera)
      balle.dessiner(screen, camera) # Ethan

      # Vérifier les collisions avec les pics
      for obstacle in gestion_niveaux.obstacles_n1:
        obstacle.dessiner(screen, camera)
        if obstacle.verifier_collision(balle):
          balle.perdre_hp(obstacle) #JJ
          hit.play()

      # Passage au niveau 2
      if gestion_niveaux.portail_n1.verifier_passage(balle):
        gestion_niveaux.numero = 2
        gestion_niveaux.reinitialiser_niveau(balle)
        camera = Camera(largeur, limite_gauche=0, limite_droite=gestion_niveaux.limite_droite_n2)

    elif gestion_niveaux.numero == 2:
      bounce.appliquer(balle, [e.rect for e in gestion_niveaux.eaux_n2], [z.rect for z in gestion_niveaux.zones_sans_gravite_n2])
      balle.mettre_a_jour(dt)
      balle.collisions(gestion_niveaux.murs_n2)
      if balle.tomber_dans_le_vide(hauteur + 100):
        hit.play()
      gestion_niveaux.checkpoint_n2.verifier_activation(balle) #Ethan
      if gestion_niveaux.checkpoint_n2.active:
        etat = "Victoire"

      camera.suivre(balle) #Baca

      screen.fill("skyblue")
      for mur in gestion_niveaux.murs_n2:
        mur.dessiner(screen, camera)
      for eau in gestion_niveaux.eaux_n2:
        eau.dessiner(screen, camera)
      for zone in gestion_niveaux.zones_sans_gravite_n2:
        zone.dessiner(screen, camera)
      gestion_niveaux.checkpoint_n2.dessiner(screen, camera) #Ethan

      for powerup in gestion_niveaux.powerups_n2:
        powerup.verifier_collision(balle, gestion_niveaux.murs_n2)
        rect_original = powerup.rect.copy()
        powerup.rect = camera.rect_decale(powerup.rect)
        powerup.dessiner(screen)
        powerup.rect = rect_original #Ethan

      balle.dessiner(screen, camera)

      for obstacle in gestion_niveaux.obstacles_n2:
        obstacle.dessiner(screen, camera)
        if obstacle.verifier_collision(balle):
          balle.perdre_hp(obstacle) #Ethan

    texte_hp = police_hp.render(f"HP: {balle.hp}", True, (0, 0, 0))
    screen.blit(texte_hp, (70, 20)) #Corentin

    texte_niv = police_niveau.render(f"Niveau {gestion_niveaux.numero}", True, (0, 0, 0))
    screen.blit(texte_niv, (850, 20)) #Corentin

    if balle.hp <= 0:
      etat = "Game Over"

  elif etat == "Game Over":
    interfacefinjeu.dessiner(screen) #Corentin

  elif etat == "Victoire":
    interfaceVictoire.dessiner(screen)

  pygame.display.flip()
  dt = clock.tick(60) / 1000

pygame.quit()