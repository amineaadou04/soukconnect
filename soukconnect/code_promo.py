import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir

_FORMAT_CODE = re.compile(r"^[A-Z0-9]{4,20}$")


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self) -> None:
        code_normalise = self.code.strip().upper()
        if not _FORMAT_CODE.match(code_normalise):
            raise ValueError("Code promo invalide.")
        if isinstance(self.pourcentage, bool) or not (1 <= self.pourcentage <= 50):
            raise ValueError("Pourcentage hors limites.")
        object.__setattr__(self, "code", code_normalise)

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Code promo expiré.")
        if sous_total < self.montant_minimum:
            raise CodePromoInvalide("Montant minimum non atteint.")
        montant = sous_total * Decimal(self.pourcentage) / Decimal("100")
        return arrondir(montant)


class RemiseCodePromo:
    def __init__(self, code_promo: CodePromo, aujourd_hui: date) -> None:
        self.code_promo = code_promo
        self.aujourd_hui = aujourd_hui

    def appliquer(self, montant: Decimal) -> Decimal:
        remise = self.code_promo.remise(montant, self.aujourd_hui)
        return montant - remise
