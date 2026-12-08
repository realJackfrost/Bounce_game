import pygame
"""Réalisé par Ethan"""

class PowerUp:
    """Base : un carré qui disparaît quand on le prend, puis réapparaît."""

    def __init__(self, x, y, couleur, symbole, delai=3000):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.couleur = couleur
        self.symbole = symbole
        self.delai = delai                  # millisecondes avant réapparition
        self.retour = 0                     # instant où il redevient actif
        self.police = pygame.font.Font(None, 32)

    def actif(self):
        return pygame.time.get_ticks() >= self.retour

    def appliquer(self, balle, murs):
        """À définir dans les classes filles. Renvoie True si l'effet a eu lieu."""
        raise NotImplementedError

    def verifier_collision(self, balle, murs):
        rect_balle = pygame.Rect(
            balle.position.x - balle.rayon,
            balle.position.y - balle.rayon,
            balle.rayon * 2,
            balle.rayon * 2,
        )
        if self.actif() and rect_balle.colliderect(self.rect):
            if self.appliquer(balle, murs):
                self.retour = pygame.time.get_ticks() + self.delai

    def dessiner(self, ecran):
        if not self.actif():
            return
        pygame.draw.rect(ecran, self.couleur, self.rect, border_radius=8)
        pygame.draw.rect(ecran, "white", self.rect, 3, border_radius=8)
        texte = self.police.render(self.symbole, True, "white")
        ecran.blit(texte, texte.get_rect(center=self.rect.center))


class PowerUpTaille(PowerUp):
    def __init__(self, x, y, delta, delai=3000):
        couleur = (0, 200, 0) if delta > 0 else (160, 0, 200)
        super().__init__(x, y, couleur, "+" if delta > 0 else "-", delai)
        self.delta = delta                  # +20 = grossir, -20 = rétrécir

    def appliquer(self, balle, murs):
        nouveau_rayon = max(15, min(80, balle.rayon + self.delta))
        if nouveau_rayon == balle.rayon:
            return False

        ancien_rayon = balle.rayon
        balle.rayon = nouveau_rayon

        # Annule le grossissement si la balle se retrouve coincée dans un mur
        if nouveau_rayon > ancien_rayon:
            for mur in murs:
                if mur.zoneballe(balle) is not None:
                    balle.rayon = ancien_rayon
                    return False
        return True


class PowerUpSoin(PowerUp):
    def __init__(self, x, y, delai=8000):
        super().__init__(x, y, (220, 0, 0), "PV", delai)

    def appliquer(self, balle, murs):
        if balle.hp >= 3:
            return False
        balle.hp += 1
        return True