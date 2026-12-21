from soukconnect.recherche import rechercher


def test_recherche_multi_mots():
    resultats = rechercher(["miel", "bio"])
    assert len(resultats) > 0
