# Movie Recommendation System

A movie discovery and recommendation application built with **Python**, **Streamlit**, and **Scikit-learn**. The system uses movie metadata, **TF-IDF**, and **cosine similarity** to recommend movies through a content-based filtering approach.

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
2. **Recommend from a description:** Enter an English description of the kind of movie you are looking for and receive up to five matching recommendations.

The system calculates similarity from movie metadata. It does not use users' ratings, watch history, or personal profiles.

## Main Features

| Feature | Description |
|---|---|
| Movie discovery | Browse an initial selection of movies. |
| Title search | Search for a movie and select it as the recommendation starting point. |
| Similarity recommendations | Return up to five movies similar to the selected title. |
| Text-based recommendations | Recommend movies from an English-language description. |
| Genre filter | Filter candidate movies by genre. |
| Release-year filter | Limit candidate movies to a selected year range. |
| Rating filter | Set a minimum movie rating. |
| Recommendation explanations | Show shared metadata for title-based recommendations or matching words for description-based recommendations. |
| Movie cards | Display available poster, title, year, rating, genres, language, runtime, and overview information. |

Filters are applied to candidate movies before the top results are selected. They do not modify the similarity scores.

## Recommendation Method

The project implements **Content-Based Filtering** using the following pipeline:

```text
Selected movie / English description
                |
                v
        Text representation
                |
                v
       TF-IDF Vectorization
                |
                v
        Cosine Similarity
                |
                v
       Apply candidate filters
                |
                v
        Rank similarity scores
                |
                v
        Return up to 5 movies
                |
                v
       Display explanations
```

### Text features

The combined text representation uses four metadata fields:

- Overview
- Genres
- Keywords
- Directors

`TfidfVectorizer` converts these text features into numerical vectors. `cosine_similarity` compares the selected movie or input description with the movie vectors. The vectorizer is fitted when the recommender is initialized and reused for recommendation requests.

### Recommendation explanations

- **By title:** the application reports shared genres, keywords, and directors where available.
- **By description:** the application reports words from the user's description that also occur in the recommended movie's text representation.

## Architecture

The application is organized around a Streamlit interface and two main Python classes:

```mermaid
flowchart TD
    U[User] --> UI[Streamlit interface<br/>app.py]
    UI --> MR[MovieRecommender<br/>src/recommender.py]
    MR --> DL[DataLoader<br/>src/data_loader.py]
    DL --> CSV[(data/movies_filtered.csv)]
    MR --> TFIDF[TF-IDF Vectorizer]
    TFIDF --> SIM[Cosine Similarity]
    SIM --> RANK[Filtering and ranking]
    RANK --> UI
    UI --> POSTERS[Movie poster images<br/>TMDB image CDN]
```

### Core components

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit interface for discovery, search, filters, movie cards, and recommendation results. |
| `DataLoader` | Loads the prepared CSV, handles relevant missing values and metadata fields, and prepares the combined text feature. |
| `MovieRecommender` | Builds TF-IDF vectors, searches titles, filters candidates, calculates cosine similarity, ranks recommendations, and generates explanations. |
| `scripts/` | Contains dataset preparation and evaluation scripts. |
| `tests/` | Contains automated tests for data loading and recommendation logic. |
| `docs/` | Contains project diagrams and evaluation results. |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web interface |
| Pandas | CSV loading and data preparation |
| NumPy | Numerical operations |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| Pytest | Automated testing |
| TMDB image CDN | Loads movie posters from available poster paths |
| Git & GitHub | Version control and source-code hosting |
| Streamlit Community Cloud | Application deployment |

## Dataset

The project was prepared from a combined TMDB/IMDb movie metadata dataset. The application uses fields including:

- `id`, `title`, and `poster_path`
- `release_date` and `overview`
- `genres`, `keywords`, and `directors`
- `original_language` and `runtime`
- `vote_average` and `vote_count`

The prepared application dataset contains **18,095 movies** and applies a minimum threshold of **100 votes**. The application reads the prepared file directly from:

```text
data/movies_filtered.csv
```

This application-ready CSV is included in the project. The large raw source dataset and the intermediate cleaned dataset are not included in the submission package to keep the package size manageable. The dataset preparation scripts are retained in `scripts/` for reference; reproducing the complete preparation pipeline requires the corresponding source/intermediate input data.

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

- Python 3 (the project was developed and tested with Python 3.13)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/alqadhi27/MovieRecommendationSystem.git
cd MovieRecommendationSystem
```

### 2. Create and activate a virtual environment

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

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

The prepared dataset is already provided at `data/movies_filtered.csv`; no additional dataset download is required to run the application.

## Run the Application Locally

From the project root, run:

```bash
python -m streamlit run app.py
```

Open the local address printed by Streamlit, normally:

```text
http://localhost:8501
```

The recommendation calculations use the local CSV dataset. Movie poster images are loaded from the TMDB image CDN, so an internet connection is required for posters to appear.

## Online Application

CineMatch is deployed on **Streamlit Community Cloud** and can be accessed here:

**https://movierecommendationsystem-slit.streamlit.app/**

The online application uses the same content-based recommendation approach and prepared movie dataset.

## Run Tests

Run the test suite from the project root:

```bash
python -m pytest -v
```

The tests use a small generated sample dataset rather than processing the full movie dataset. They cover data loading, metadata preparation, text-feature construction, title search, recommendation ranking, filtering, and recommendation explanations.

The project test suite contains **43 tests**. The recorded local test run completed successfully with all 43 tests passing.

## Scope and Limitations

- Description-based recommendations accept English text.
- Similarity is based on shared text features; the system does not interpret meaning in the same way as a language model.
- The project uses content-based filtering; it does not implement collaborative filtering or learning from users' watch histories.
- Poster availability depends on each movie's `poster_path` and an internet connection.
- The recommendation process does not require a database or an external AI service.

## Academic Context

CineMatch is an individual academic mini-project for the course **Outils de Travail Collaboratif (Génie Logiciel et Données)**. It applies data preparation, object-oriented Python, content-based recommendation, an interactive Streamlit interface, UML modelling, and automated testing.

## Links

- **Live application:** https://movierecommendationsystem-slit.streamlit.app/
- **GitHub repository:** https://github.com/alqadhi27/MovieRecommendationSystem
