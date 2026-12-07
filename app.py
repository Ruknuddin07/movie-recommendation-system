"""Movie Recommendation System command-line demo."""

import argparse
import csv
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_catalog(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def recommend(catalog, title, top_k=5):
    if top_k < 1 or len(catalog) < 2:
        raise ValueError("Use a positive result count and at least two movies.")
    titles = [movie["title"].strip().casefold() for movie in catalog]
    if len(set(titles)) != len(titles) or not all(titles):
        raise ValueError("Movie titles must be nonempty and unique.")
    target = title.strip().casefold()
    if target not in titles:
        raise ValueError("Unknown title. Run with --list to see the catalog.")
    selected = titles.index(target)
    matrix = TfidfVectorizer(stop_words="english").fit_transform(
        [movie["overview"] for movie in catalog])
    plots = cosine_similarity(matrix[selected], matrix)[0]
    genres = [{genre.strip().casefold() for genre in movie["genres"].split("|")
               if genre.strip()} for movie in catalog]
    results = []
    for index, movie in enumerate(catalog):
        if index == selected:
            continue
        shared = genres[selected] & genres[index]
        genre_similarity = len(shared) / max(1, len(genres[selected] | genres[index]))
        score = 0.65 * float(plots[index]) + 0.35 * genre_similarity
        if score > 0:
            results.append(dict(title=movie["title"], similarity=score, shared_genres=sorted(shared)))
    return sorted(results, key=lambda row: (-row["similarity"], row["title"]))[:top_k]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("title", nargs="?")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--data", type=Path, default=Path(__file__).parent / "data/movies.csv")
    args = parser.parse_args()
    if bool(args.title) == args.list:
        parser.error("Provide a title or --list.")
    try:
        catalog = load_catalog(args.data)
        result = [row["title"] for row in catalog] if args.list else recommend(catalog, args.title, args.top_k)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
