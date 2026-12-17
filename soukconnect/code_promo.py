import re
from dataclasses import dataclass
from decimal import Decimal

from soukconnect.outils import arrondir

_FORMAT_CODE = re.compile(r"^[A-Z0-9]{4,20}$")


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int

    def __post_init__(self) -> None:
        code_normalise = self.code.strip().upper()
        if not _FORMAT_CODE.match(code_normalise):
            raise ValueError("Code promo invalide.")
        if isinstance(self.pourcentage, bool) or not (1 <= self.pourcentage <= 50):
            raise ValueError("Pourcentage hors limites.")
        object.__setattr__(self, "code", code_normalise)

    def remise(self, sous_total: Decimal, aujourd_hui) -> Decimal:
        montant = sous_total * Decimal(self.pourcentage) / Decimal("100")
        return arrondir(montant)
