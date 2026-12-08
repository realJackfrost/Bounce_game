import pygame

"""Cette partie a entierement été réalisée par Corentin"""
class Bounce:
    def __init__(self, balle):
        self.gravite_normale = balle.gravite
        self.rayon_depart = balle.rayon

    def _rect_balle(self, balle):
        return pygame.Rect(
            balle.position.x - balle.rayon,
            balle.position.y - balle.rayon,
            balle.rayon * 2,
            balle.rayon * 2,
        )

    def masse(self, balle):
        rapport = balle.rayon / self.rayon_depart
        return rapport ** 2

    def rebond(self, balle, rebond):
        rapport = balle.rayon / self.rayon_depart
        facteur = 1 + (rapport - 1) * 0.5
        facteur = max(0.5, min(2.5, facteur))
        return rebond * facteur

    def appliquer(self, balle, eaux, zones_sans_gravite):
        balle.gravite = self.gravite_normale
        rect_balle = self._rect_balle(balle)

        # Zones sans gravité
        for zone in zones_sans_gravite:
            if rect_balle.colliderect(zone):
                balle.gravite = 0
                return

        # Eau
        for eau in eaux:
            if rect_balle.colliderect(eau):
                rapport = balle.rayon / self.rayon_depart
                if rapport > 1.1:
                    balle.gravite = -300
                elif rapport < 0.9:
                    balle.gravite = 1500
                return

# Corentin