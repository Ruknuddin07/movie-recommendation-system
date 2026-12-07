# Movie Recommendation System

An AI/ML portfolio project for Ruknuddin07, BE CSE (AI & ML), class of 2027.

Fit TF-IDF on movie overviews, combine plot cosine similarity with genre Jaccard similarity, and rank related titles. The output includes shared genres and numerical score.

## Setup

Use Python 3.13. From this project directory, create a virtual environment and install the dependencies.

```bash
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS or Linux.

```bash
python -m pip install -r requirements.txt
python app.py "Orbit Rescue" --top-k 3
python -m unittest discover -v
```

## Data

`data/movies.csv` contains eight original fictional titles. Supply your own authorized catalog via `--data path/to/movies.csv` using `title`, `genres` (pipe-delimited), and `overview`. Run `python app.py --list` to see available titles.

## Limitations

The catalog is fictional. Content similarity favors overlapping genre and vocabulary, and cannot learn individual taste or collaborative trends. Scores are ranking signals.

## Attribution

Project code and fictional fixtures were created with AI assistance for this portfolio. No third-party dataset or pretrained model is bundled. Libraries used include [scikit-learn](https://scikit-learn.org/). Each library retains its own license.
