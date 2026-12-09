# Mon Poste de Data Analyst

Dépot de vérification de mon environnement de travail.
## Outils installés
- Terminal : CMD et Git Bach
- Git : version 2.56.1
# Mon poste de Data Analyst

Dépôt de validation de mon environnement de travail, réalisé par **Prénom Nom**.

## Outils installés

| Outil | Version | Statut |
|---|---|---|
| Git / Git Bash | 2.56.1 | OK |
| VS Code | 1.149.1 | OK |
| Python | 3.14.6 | OK |
| pandas | 3.1.2 | OK |
| Notebook (Jupyter VS Code ou Colab) | 2025.9.1 | OK |
| MySQL Server | 8.4.13 | OK |
| MySQL Workbench | 26.10.0.1 | OK |
| Power BI Desktop | 2.160.1233.0 64-bit (November 2026)| OK |

## Structure du dépôt

- `donnees/` : fichier de ventes de Café Data (janvier 2026)
- `scripts/` : `hello.py` et `ventes.py`
- `notebooks/` : analyse exploratoire avec graphique
- `sql/` : requêtes MySQL
- `powerbi/` : rapport Power BI
- `captures/` : preuves de fonctionnement de chaque outil

## Lancer le projet

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python scripts/ventes.py
```

## Résultat : chiffre d'affaires par produit

| Produit | CA (euros) |
|late|280|
| cappuccino | 164 |
| expresso | 140|
| cookie| 114 |
| chocolat | 87 |
| croissant | 64 |
| **Total** | **849** |

Le même résultat est obtenu en Python, dans le notebook, en SQL et dans Power BI.

## Captures

### Terminal CMD
![CMD](captures/captures01_cmd.png)

### Git Bash
![Git Bash](captures/capture-02_gitbash.png)

### Dépôt GitHub
![GitHub](captures/capture_03_GitHub.png)

### Python : hello.py
![hello.py](captures/capture04_python_hello.png)

### Python : ventes.py
![ventes.py](captures/capture_05_python_ventes.png)

### Notebook
![Notebook](captures/caputure_06_notebook.png)

### MySQL Workbench
![MySQL](captures/capture_07_mysql.png)

### Power BI
![Power BI](captures/capture_08_powerbi.png)

## Ce que j'ai appris / mes difficultés

- J’ai découvert et appris à utiliser plusieurs nouveaux outils pour la première fois, notamment MySQL Workbench, Jupyter Notebook et Power BI. Cette découverte m’a permis de mieux comprendre leur utilité et leur importance dans le domaine de la Data Analysis, notamment pour la gestion, l’analyse, le traitement et la visualisation des données.
- J'ai quelques difficultés dans la mise en pratique. J’ai besoin de plus de temps pour comprendre les consignes et réaliser les exercices.