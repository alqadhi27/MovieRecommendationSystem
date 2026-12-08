# 🎬 CineMatch — Movie Recommendation System

A content-based movie discovery application built with **Python**, **Streamlit**, and **Scikit-learn**. CineMatch recommends movies using their metadata through **TF-IDF vectorization** and **cosine similarity**.

<p align="center">
  <a href="https://movierecommendationsystem-slit.streamlit.app/"><strong>Open the live application</strong></a>
  &nbsp; | &nbsp;
  <a href="https://github.com/alqadhi27/MovieRecommendationSystem">GitHub repository</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Scikit--learn-TF--IDF-orange?logo=scikitlearn&logoColor=white" alt="Scikit-learn" />
  <img src="https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white" alt="Pytest" />
</p>

## Overview

CineMatch helps users discover movies in two ways:

1. **Find similar movies:** Search for a movie by title, select it, and receive up to five recommendations.
2. **Recommend from a description:** Describe the kind of movie you want in English and receive up to five matching movies.

The system calculates similarity from movie content and metadata. It does not use users' ratings, watch history, or personal profiles.

## Main Features

| Feature | Description |
|---|---|
| Movie discovery | Browse an initial selection of movies using the Most Voted or Random view. |
| Title search | Search for a movie and select it as the recommendation starting point. |
| Similarity recommendations | Return up to five movies similar to the selected title. |
| Text-based recommendations | Recommend movies from an English-language description. |
| Genre filter | Filter candidate movies by one or more selected genres. |
| Release-year filter | Limit candidate movies to a selected year range. |
| Rating filter | Set a minimum movie rating. |
| Recommendation explanations | Show shared genres, keywords, and directors for title-based recommendations, or matching words for description-based recommendations. |
| Movie cards | Display available posters, titles, years, ratings, genres, languages, runtimes, and overviews. |

Filters are applied to candidate movies before the top results are selected. They do not modify the similarity scores.

## Recommendation Method

The project implements **Content-Based Filtering** using the following pipeline:

```text
Selected Movie / English Description
                 |
                 v
          Text Representation
                 |
                 v
         TF-IDF Vectorization
                 |
                 v
          Cosine Similarity
                 |
                 v
        Apply Candidate Filters
                 |
                 v
         Rank Similarity Scores
                 |
                 v
         Return Up to 5 Movies
                 |
                 v
        Display Recommendations
```

### Text Features

The combined text representation uses four metadata fields:

- Overview
- Genres
- Keywords
- Directors

`TfidfVectorizer` converts the combined text into numerical vectors. `cosine_similarity` compares the selected movie or input description with the movie vectors. The vectorizer is fitted when the recommender is initialized and reused for recommendation requests.

### Recommendation Explanations

- **By title:** The application reports shared genres, keywords, and directors where available.
- **By description:** The application reports words from the user's description that also occur in the recommended movie's text representation.

## Architecture

The application is organized around a Streamlit interface and two main Python classes:

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Interface<br/>app.py]
    UI --> MR[MovieRecommender<br/>src/recommender.py]
    MR --> DL[DataLoader<br/>src/data_loader.py]
    DL --> CSV[(data/movies_filtered.csv)]
    MR --> TFIDF[TF-IDF Vectorizer]
    TFIDF --> SIM[Cosine Similarity]
    SIM --> FILTER[Filtering and Ranking]
    FILTER --> UI
    UI -.-> POSTERS[TMDB Image CDN]
```

### Core Components

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit interface for discovery, title search, filters, movie cards, and recommendation results. |
| `DataLoader` | Loads the prepared CSV, handles relevant missing values and metadata fields, and prepares the combined text feature. |
| `MovieRecommender` | Builds TF-IDF vectors, searches titles, filters candidates, calculates cosine similarity, ranks recommendations, and generates explanations. |
| `scripts/clean_dataset.py` | Filters and deduplicates the source dataset and writes the cleaned intermediate dataset. |
| `scripts/prepare_dataset.py` | Produces the filtered application dataset from the cleaned dataset. |
| `scripts/evaluate.py` | Measures data preparation and recommendation response times and generates qualitative recommendation examples. |
| `tests/` | Contains automated tests for data loading and recommendation logic. |
| `docs/` | Contains UML diagrams and evaluation results. |

## Dataset

The project uses the **TMDB-IMDb Movies Dataset** published by HenryWaltson on Hugging Face.

**Original dataset:**  
[HenryWaltson / TMDB-IMDB-Movies-Dataset](https://huggingface.co/datasets/HenryWaltson/TMDB-IMDB-Movies-Dataset)

### Dataset Preparation

The dataset was processed in three stages:

| Stage | Number of Movies |
|---|---:|
| Original dataset | 434,803 |
| After cleaning and deduplication | 317,585 |
| Final application dataset | 18,095 |

The final application dataset keeps movies with at least **100 votes** (`vote_count >= 100`).

The dataset preparation pipeline consists of:

1. `scripts/clean_dataset.py`: keeps released, non-adult movies with an overview and genres, then selects the most complete record for each movie ID.
2. `scripts/prepare_dataset.py`: checks the required columns and keeps movies with at least 100 votes.

### Metadata Fields

The application dataset contains:

- Movie ID and title
- Poster path
- Release date
- Overview
- Genres
- Keywords
- Directors
- Original language
- Runtime
- Average rating
- Vote count

### Features Used for Similarity

Only the following fields are combined into the recommendation text:

- Overview
- Genres
- Keywords
- Directors

Other fields are used for searching, filtering, sorting, or displaying movie information.

The prepared application dataset is included in this repository:

`data/movies_filtered.csv`

The raw source CSV and the intermediate cleaned dataset are not included in the submission package to keep its size manageable. Reproducing the complete preparation pipeline requires the corresponding source and intermediate input data.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| Streamlit | Interactive application interface |
| Pandas | Dataset loading and preparation |
| NumPy | Numerical operations |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| Pytest | Automated testing |
| TMDB Image CDN | Displaying movie poster images |
| Git & GitHub | Version control and source-code hosting |
| Streamlit Community Cloud | Application deployment |

## Evaluation

The project includes an evaluation script that measures data preparation time, model startup time, and recommendation response times.

### Performance Snapshot

The following measurements are from the current local evaluation run, using 20 repetitions for the operations:

| Operation | Average Time | Worst Time |
|---|---:|---:|
| `DataLoader.prepare()` | 0.30 s | — |
| Full startup (preparation + TF-IDF fitting) | 0.86 s | — |
| Title search | 6.1 ms | 10.8 ms |
| Recommendations by title | 13.8 ms | 15.4 ms |
| Recommendations by title with filters | 18.9 ms | 20.1 ms |
| Recommendations by description | 12.6 ms | 14.6 ms |

The TF-IDF matrix contains **18,095 movies × 49,120 features**.

These timings depend on the execution environment and should be treated as local measurements, not universal performance guarantees.

### Qualitative Evaluation

The evaluation script also records sample recommendations for selected titles and English descriptions. These examples help inspect whether the returned movies share relevant metadata or words with the input.

The current evaluation is based on runtime measurements and qualitative examples. It does not calculate formal ranking-accuracy metrics such as Precision@K or Recall@K.

Run the evaluation script from the project root:

```bash
python scripts/evaluate.py
```

The script writes its results to:

`docs/evaluation_results.txt`

## Project Structure

```text
MovieRecommendationSystem/
├── .gitignore
├── README.md
├── app.py
├── requirements.txt
├── cahier_des_charges.pdf
├── data/
│   └── movies_filtered.csv
├── docs/
│   ├── class_diagram.puml
│   ├── evaluation_results.txt
│   ├── sequence_description.puml
│   ├── sequence_title.puml
│   ├── use_case.puml
│   └── use_case_detail.puml
├── scripts/
│   ├── clean_dataset.py
│   ├── evaluate.py
│   └── prepare_dataset.py
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   └── recommender.py
└── tests/
    ├── conftest.py
    ├── test_data_loader.py
    └── test_recommender.py
```

## Installation

### Prerequisites

- Python 3.13
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/alqadhi27/MovieRecommendationSystem.git
cd MovieRecommendationSystem
```

### 2. Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The prepared dataset is included at `data/movies_filtered.csv`; no additional dataset download is required to run the application.

## Run the Application Locally

From the project root:

```bash
python -m streamlit run app.py
```

Open the local address provided by Streamlit, usually:

```text
http://localhost:8501
```

Movie recommendations are calculated locally from the CSV dataset. Poster images are loaded from the TMDB Image CDN, so an internet connection is required for posters to appear.

## Online Application

CineMatch is deployed on **Streamlit Community Cloud** and can be accessed here:

**https://movierecommendationsystem-slit.streamlit.app/**

The online application uses the same content-based recommendation approach and prepared movie dataset.

## Run Tests

Run the automated test suite from the project root:

```bash
python -m pytest -v
```

The tests use a small synthetic dataset rather than processing the full movie dataset. They cover data loading, missing-file handling, metadata preparation, text-feature construction, title search, recommendation ranking, genre/year/rating filtering, and recommendation explanations.

The project test suite contains **43 tests**. The latest recorded local run completed successfully with all 43 tests passing.

## Scope and Limitations

- Description-based recommendations accept English text.
- Similarity is based on textual features and shared metadata; the system does not interpret meaning in the same way as a language model.
- The project uses content-based filtering; it does not implement collaborative filtering or recommendations learned from users' watch histories.
- The current evaluation includes runtime measurements and qualitative examples, but not formal ranking-accuracy metrics such as Precision@K or Recall@K.
- Poster availability depends on each movie's poster path and internet connectivity.
- The recommendation process does not require a database or an external AI service.

## Academic Context

CineMatch is an individual academic mini-project for the course **Outils de Travail Collaboratif (Génie Logiciel et Données)**. It applies data preparation, object-oriented Python, content-based recommendation, an interactive Streamlit interface, UML modelling, and automated testing.

## Links

- **Live application:** https://movierecommendationsystem-slit.streamlit.app/
- **GitHub repository:** https://github.com/alqadhi27/MovieRecommendationSystem
