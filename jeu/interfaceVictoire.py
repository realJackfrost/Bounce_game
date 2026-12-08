import pygame
"""Écran de victoire, sur le modèle de Interfacefinjeu"""


class InterfaceVictoire:
    def __init__(self, largeur=1000, hauteur=700):
        self.largeur = largeur
        self.police_titre = pygame.font.Font(None, 90)
        self.police_bouton = pygame.font.Font(None, 45)

        self.bouton_rejouer = pygame.Rect(0, 0, 240, 70)
        self.bouton_rejouer.center = (largeur // 2, hauteur // 2 + 20)

        self.bouton_quitter = pygame.Rect(0, 0, 240, 70)
        self.bouton_quitter.center = (largeur // 2, hauteur // 2 + 110)

    def dessiner(self, ecran):
        ecran.fill("black")

        # Titre et sous-titre, centrés horizontalement
        titre = self.police_titre.render("Félicitations !", True, (255, 110, 10))
        ecran.blit(titre, titre.get_rect(center=(self.largeur // 2, 200)))

        sous_titre = self.police_bouton.render("Vous avez fini le jeu !", True, (255, 255, 255))
        ecran.blit(sous_titre, sous_titre.get_rect(center=(self.largeur // 2, 280)))

        # Bouton Rejouer
        pygame.draw.rect(ecran, (255, 110, 10), self.bouton_rejouer)
        texte_rejouer = self.police_bouton.render("Rejouer", True, (255, 255, 255))
        ecran.blit(texte_rejouer, texte_rejouer.get_rect(center=self.bouton_rejouer.center))

        # Bouton Quitter
        pygame.draw.rect(ecran, (255, 110, 10), self.bouton_quitter)
        texte_quitter = self.police_bouton.render("Quitter", True, (255, 255, 255))
        ecran.blit(texte_quitter, texte_quitter.get_rect(center=self.bouton_quitter.center))

    def bouton_clique(self, event):
        """True si le clic gauche est sur Rejouer."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.bouton_rejouer.collidepoint(event.pos)
        return False

    def bouton_quitter_clique(self, event):
        """True si le clic gauche est sur Quitter."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.bouton_quitter.collidepoint(event.pos)
        return False