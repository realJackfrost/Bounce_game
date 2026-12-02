import pygame


class Interfacefinjeu:

    def __init__(self, largeur=1000, hauteur=700):
        self.largeur = largeur
        self.hauteur = hauteur

        self.police = pygame.font.Font(None, 60)
        self.police_bouton = pygame.font.Font(None, 35)

        self.bouton = pygame.Rect(0, 0, 220, 70)
        self.bouton.center = (largeur // 2, hauteur // 2 + 80)

    def dessiner(self, ecran):
        ecran.fill("black")

        texte = self.police.render("GAME OVER", True, "white")
        texte_rect = texte.get_rect(
            center=(self.largeur // 2, self.hauteur // 2 - 50)
        )
        ecran.blit(texte, texte_rect)

        pygame.draw.rect(ecran, (255, 110, 10), self.bouton)

        texte_bouton = self.police_bouton.render(
            "Recommencer", True, "white"
        )

        texte_rect = texte_bouton.get_rect(center=self.bouton.center)
        ecran.blit(texte_bouton, texte_rect)

    def bouton_clique(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.bouton.collidepoint(event.pos)

        return False