from collections import defaultdict


class IndexInverse:
    def __init__(self, documents: dict[str, str] | None = None) -> None:
        self._index: dict[str, set[str]] = defaultdict(set)
        if documents:
            for doc_id, texte in documents.items():
                self.ajouter(doc_id, texte)

    def ajouter(self, doc_id: str, texte: str) -> None:
        mots = {m.strip().lower() for m in texte.split() if m.strip()}
        for mot in mots:
            self._index[mot].add(doc_id)

    def rechercher(self, mots: list[str] | str) -> list[str]:
        if isinstance(mots, str):
            termes = [m.strip().lower() for m in mots.split() if m.strip()]
        else:
            termes = [m.strip().lower() for m in mots if m.strip()]
        if not termes:
            return []
        ensembles = [self._index.get(t, set()) for t in termes]
        return sorted(set.intersection(*ensembles))


_INDEX_DEFAUT = IndexInverse(
    {
        "doc-1": "miel bio de montagne",
        "doc-2": "huile argan bio",
        "doc-3": "miel naturel",
    }
)


def rechercher(mots: list[str] | str, index: IndexInverse | None = None) -> list[str]:
    cible = index if index is not None else _INDEX_DEFAUT
    return cible.rechercher(mots)
