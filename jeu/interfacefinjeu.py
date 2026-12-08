import pygame
"""Fait par Corentin"""
class Interfacefinjeu:
    def __init__(self, largeur=1000, hauteur=700):
        self.police_titre = pygame.font.Font(None, 80)
        self.police_bouton = pygame.font.Font(None, 45)

        self.bouton_rejouer = pygame.Rect(0, 0, 240, 70)
        self.bouton_rejouer.center = (largeur // 2, hauteur // 2 + 20)

        self.bouton_menu = pygame.Rect(0, 0, 240, 70)
        self.bouton_menu.center = (largeur // 2, hauteur // 2 + 110)

    def dessiner(self, ecran):
        ecran.fill("black")

        texte_go = self.police_titre.render("Game Over", True, (255, 110, 10))
        ecran.blit(texte_go, (350, 220))

        pygame.draw.rect(ecran, (255, 110, 10), self.bouton_rejouer)
        texte_rejouer = self.police_bouton.render("Rejouer", True, (255, 255, 255))
        rect_rejouer = texte_rejouer.get_rect(center=self.bouton_rejouer.center)
        ecran.blit(texte_rejouer, rect_rejouer)

    def bouton_clique(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.bouton_rejouer.collidepoint(event.pos)
            
        return False 
    