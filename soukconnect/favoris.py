"""Gestion de la liste de favoris (US-34)."""

from __future__ import annotations

from soukconnect.produit import ProduitEnStock

TAILLE_MAXIMALE = 50


class ListeFavorisPleine(Exception):  # noqa: N818
    """Levée lorsque la liste de favoris atteint sa taille maximale."""


class ListeFavoris:
    """Liste ordonnée de produits favoris sans doublons."""

    def __init__(self) -> None:
        self._produits: dict[str, ProduitEnStock] = {}

    def ajouter(self, produit: ProduitEnStock) -> bool:
        if produit.sku in self._produits:
            return False
        if len(self._produits) >= TAILLE_MAXIMALE:
            raise ListeFavorisPleine("Liste de favoris pleine.")
        self._produits[produit.sku] = produit
        return True

    def retirer(self, produit: ProduitEnStock) -> None:
        self._produits.pop(produit.sku, None)

    def produits(self) -> list[ProduitEnStock]:
        return list(self._produits.values())

    def __contains__(self, produit: object) -> bool:
        if not isinstance(produit, ProduitEnStock):
            return False
        return produit.sku in self._produits
