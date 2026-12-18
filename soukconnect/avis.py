from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal


class AvisRefuse(Exception):
    """Exception levee lorsqu'un avis est refuse."""


@dataclass
class Avis:
    client_email: str
    produit_reference: str
    note: int
    commentaire: str = ""
    signalements: set[str] = field(default_factory=set)

    @property
    def est_masque(self) -> bool:
        return len(self.signalements) >= 3


def _reference_produit(produit: object) -> str:
    for attr in ("reference", "code", "id", "nom"):
        val = getattr(produit, attr, None)
        if isinstance(val, str) and val:
            return val
    return str(produit)


def _email_client(client: object) -> str:
    email = getattr(client, "email", None)
    if isinstance(email, str) and email:
        return email.lower()
    return str(client).lower()


def _commande_contient_produit_livre(commande: object, ref_produit: str) -> bool:
    statut = str(getattr(commande, "statut", "")).lower()
    if "livr" not in statut:
        return False
    for attr in ("articles", "lignes", "items", "produits"):
        elements = getattr(commande, attr, None)
        if elements is None:
            continue
        for item in elements:
            prod = getattr(item, "produit", item)
            if _reference_produit(prod) == ref_produit:
                return True
    return False


class ServiceAvis:
    def __init__(self) -> None:
        self._avis_par_produit: dict[str, list[Avis]] = {}

    def publier(
        self,
        client: object,
        produit: object,
        note: int,
        commentaire: str,
        commandes: Iterable[object],
    ) -> Avis:
        if isinstance(note, bool) or not isinstance(note, int) or not (1 <= note <= 5):
            raise AvisRefuse("La note doit etre comprise entre 1 et 5.")

        if len(commentaire) > 500:
            raise AvisRefuse("Le commentaire ne peut pas depasser 500 caracteres.")

        ref_produit = _reference_produit(produit)
        email = _email_client(client)

        a_recu = any(
            _commande_contient_produit_livre(cmd, ref_produit) for cmd in commandes
        )
        if not a_recu:
            raise AvisRefuse("Seul un client qui a reçu ce produit peut le noter.")

        existants = self._avis_par_produit.setdefault(ref_produit, [])
        if any(a.client_email == email for a in existants):
            raise AvisRefuse("Un seul avis est autorise par client et par produit.")

        avis = Avis(
            client_email=email,
            produit_reference=ref_produit,
            note=note,
            commentaire=commentaire,
        )
        existants.append(avis)
        return avis

    def signaler(self, avis: Avis, client: object) -> None:
        avis.signalements.add(_email_client(client))

    def avis_visibles(self, produit: object) -> list[Avis]:
        ref_produit = _reference_produit(produit)
        return [a for a in self._avis_par_produit.get(ref_produit, []) if not a.est_masque]

    def note_moyenne(self, produit: object) -> Decimal | None:
        visibles = self.avis_visibles(produit)
        if not visibles:
            return None
        moyenne = Decimal(sum(a.note for a in visibles)) / Decimal(len(visibles))
        return moyenne.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
