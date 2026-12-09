# TP SQLAlchemy · Chinook

TP d'ORM en Python avec **SQLAlchemy 2** : on charge les données Chinook (une boutique de musique) depuis des fichiers CSV dans une base SQLite, puis on répond à 12 questions, une fonction Python par question.

L'énoncé est dans [exercices.md](exercices.md).

## Les fichiers

| Fichier | Rôle |
|---|---|
| `data/` | les 7 fichiers CSV (artistes, albums, genres, morceaux, playlists, ventes) |
| `modeles.py` | décrit les 7 tables : une classe Python = une table |
| `charger.py` | crée `chinook.db` et la remplit avec les CSV (à lancer une fois) |
| `questions.py` | les 12 questions, une fonction par question, et l'affichage des résultats |
| `resultats.txt` | les réponses obtenues en lançant `python questions.py` |

```
CSV  →  charger.py  →  chinook.db  →  questions.py  →  réponses
             ↑                              ↑
             └──────── modeles.py ──────────┘
```

## Lancer le projet

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python charger.py
python questions.py
```

## Notions utilisées

| SQLAlchemy | SQL |
|---|---|
| `select(Artist)` | `SELECT ... FROM artists` |
| `.where(...)` | `WHERE` |
| `.order_by(...)`, `.desc()` | `ORDER BY ... DESC` |
| `.limit(10)` | `LIMIT 10` |
| `.join(Album, ...)` | `JOIN albums ON ...` |
| `func.count / sum / avg` | `COUNT / SUM / AVG` |
| `.group_by(...)` | `GROUP BY` |
