from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int

    def remise(self, sous_total: Decimal, aujourd_hui) -> Decimal:
        return (sous_total * Decimal(self.pourcentage) / Decimal("100")).quantize(Decimal("0.01"))
