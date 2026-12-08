from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "TMDB_IMDB_Movies_Dataset.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "movies_cleaned.csv"

IMPORTANT_COLUMNS = [
    "title",
    "overview",
    "genres",
    "keywords",
    "directors",
    "cast",
    "release_date",
]


def clean_dataset():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE, low_memory=False)

    print("===== ORIGINAL DATASET =====")
    print("Total rows:", len(df))
    print("Unique TMDB IDs:", df["id"].nunique())

    filtered = df[
        (df["status"] == "Released")
        & (df["adult"] == False)
        & df["overview"].notna()
        & df["genres"].notna()
    ].copy()

    filtered["completeness"] = (
        filtered[IMPORTANT_COLUMNS].notna().sum(axis=1)
    )

    filtered["has_release_date"] = filtered["release_date"].notna()

    cleaned = (
        filtered.sort_values(
            ["completeness", "has_release_date"],
            ascending=[False, False],
        )
        .drop_duplicates(subset="id", keep="first")
        .drop(columns=["completeness", "has_release_date"])
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(OUTPUT_FILE, index=False)

    print("\n===== CLEANING RESULTS =====")
    print("Final unique movies:", len(cleaned))
    print("Duplicate IDs remaining:", cleaned["id"].duplicated().sum())
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    clean_dataset()
