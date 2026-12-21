# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Binôme

| Nom | Compte GitHub | Rôle au TP1 |
|---|---|---|
| Amine AADOU | @amineaadou04 | pilote |

## Installer le projet

```bash
git clone https://github.com/amineaadou04/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows (PowerShell) : .venv\Scripts\Activate.ps1
# Linux / macOS        : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [ ] TP2 · Modèle objet
- [ ] TP3 · Héritage et interfaces
- [ ] TP4 · Structures linéaires
- [ ] TP5 · Arbres et complexité
- [ ] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA

## TP6 — SonarQube Cloud & Qualité

- **Quality Gate :** Passed (Overall Code)
- **Fiabilité (Reliability) :** Note C (1 issue Medium)
- **Sécurité (Security) :** Note A (0 issues)
- **Security Hotspots :** Note A (0 hotspots)
- **Maintenabilité (Maintainability) :** Note A (0 issues)
- **Couverture (Coverage) :** 92.9%
- **Duplications :** 0.0%

![SonarQube Overview & Security](docs/sonar-overview-security.png)
![SonarQube Security Hotspots](docs/sonar-security-hotspots.png)
![SonarQube Reliability](docs/sonar-reliability.png)
![SonarQube Maintainability](docs/sonar-maintainability.png)

## Fonctionnalités

- US-33 · Recherche par mots-clés, sans accents ni majuscules
## Fonctionnalités

- US-34 · Liste de favoris (50 produits au plus)