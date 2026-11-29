# 🎬 CineMatch — Movie Recommendation System

A content-based movie discovery application built with **Python**, **Streamlit**, and **Scikit-learn**. CineMatch recommends movies using their content and metadata through **TF-IDF Vectorization** and **Cosine Similarity**.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Scikit--learn-TF--IDF-orange?logo=scikitlearn&logoColor=white" alt="Scikit-learn" />
  <img src="https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white" alt="Pytest" />
</p>

## Overview

CineMatch helps users discover movies in two ways:

1. **Find Similar Movies:** Search for a movie by title, select it, and receive up to five recommendations.
2. **Recommend from a Description:** Describe the kind of movie you want in English and receive up to five matching movies.

The system uses movie content and metadata rather than user viewing history or collaborative filtering.

## Screenshots

<!-- Add the actual screenshots to assets/screenshots/ before uncommenting these image links.

### Movie Discovery
![Movie Discovery](assets/screenshots/home.png)

### Recommendations by Title
![Title Recommendations](assets/screenshots/title-recommendations.png)

### Recommendations by Description
![Description Recommendations](assets/screenshots/description-recommendations.png)

### Filters and Explanations
![Filters and Explanations](assets/screenshots/filters-and-explanations.png)
-->

*Screenshots of the current interface will be added here.*

## Main Features

| Feature | Description |
|---|---|
| Movie Discovery | Browse a selection of movies using the Most Voted or Random view. |
| Title Search | Search movie titles and choose from matching results. |
| Similarity Recommendations | Receive up to five movies similar to the selected movie. |
| Text-Based Recommendations | Find movies using an English-language description. |
| Genre Filter | Filter movies by one or more selected genres. |
| Release-Year Filter | Restrict results to a selected release-year range. |
| Rating Filter | Set a minimum movie rating. |
| Recommendation Explanations | See shared metadata or matching words behind recommendations. |
| Movie Cards | Display posters, titles, years, ratings, genres, language, runtime, and overviews. |

Filters are applied to candidate movies before selecting the top results. They do not change the similarity scores.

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

The text representation combines four metadata fields:

- Overview
- Genres
- Keywords
- Directors

`TfidfVectorizer` converts the combined text into numerical vectors. `cosine_similarity` measures the similarity between the selected movie or user description and the movies in the dataset.

The TF-IDF vectorizer is fitted once when the recommendation model is initialized and reused for subsequent recommendation requests.

### Recommendation Explanations

- **By Title:** The system identifies shared genres, keywords, and directors between the selected movie and each recommendation.
- **By Description:** The system identifies words from the user's description that also occur in the recommended movie's text representation.

## Architecture

The application is organized into three main layers:

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Interface<br/>app.py]
    UI --> MR[MovieRecommender<br/>src/recommender.py]
    MR --> DL[DataLoader<br/>src/data_loader.py]
    DL --> CSV[(movies_filtered.csv)]
    MR --> TFIDF[TF-IDF Vectorizer]
    TFIDF --> SIM[Cosine Similarity]
    SIM --> FILTER[Filtering and Ranking]
    FILTER --> UI
    UI -.-> POSTERS[TMDB Image CDN]
```

### Core Components

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit presentation layer: browsing, title search, filters, movie cards, and recommendation results. |
| `DataLoader` | Reads the prepared CSV, cleans selected fields, splits metadata lists, and builds combined text features. |
| `MovieRecommender` | Fits TF-IDF, searches titles, filters candidates, calculates similarity, ranks recommendations, and generates explanations. |
| `prepare_dataset.py` | Produces the filtered application dataset from the cleaned dataset. |
| `evaluate.py` | Measures loading and recommendation response times and generates qualitative recommendation samples. |
| `tests/` | Contains automated tests for the data loader and recommendation logic. |

## Dataset

The project uses the **TMDB-IMDB Movies Dataset** published by HenryWaltson on Hugging Face.

**Original dataset:**  
[HenryWaltson / TMDB-IMDB-Movies-Dataset](https://huggingface.co/datasets/HenryWaltson/TMDB-IMDB-Movies-Dataset)

### Dataset Preparation

The dataset was processed in three stages:

| Stage | Number of Movies |
|---|---:|
| Original dataset | 434,803 |
| After cleaning and deduplication | 317,585 |
| Final application dataset | 18,095 |

The final dataset keeps movies with at least **100 votes** (`vote_count >= 100`).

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

The final prepared dataset is included in this repository:

`data/movies_filtered.csv`

The raw source CSV and the intermediate cleaned dataset are not included.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| Streamlit | Interactive application interface |
| Pandas | Dataset loading and preparation |
| NumPy | Numerical operations |
| Scikit-learn | TF-IDF and cosine similarity |
| SciPy | Sparse matrix support through the Scikit-learn workflow |
| Pytest | Automated testing |
| Git & GitHub | Version control and project hosting |
| TMDB Image CDN | Displaying movie poster images |

## Evaluation

The project includes an evaluation script that measures dataset preparation time, model startup time, and recommendation response times.

### Performance Snapshot

The following measurements were recorded in the local evaluation run over 20 repetitions:

| Operation | Average Time |
|---|---:|
| Data preparation | 0.32 s |
| Full startup (preparation + TF-IDF fitting) | 0.86 s |
| Title search | 4.9 ms |
| Recommendations by title | 13.9 ms |
| Recommendations by title with filters | 19.0 ms |
| Recommendations by description | 11.9 ms |

The TF-IDF matrix contains **18,095 movies × 49,120 features**.

These timings are environment-dependent and should be treated as local measurements, not universal performance guarantees.

### Evaluation Script

Run the evaluation script from the project root:

```bash
python scripts/evaluate.py
```

The script prints the results and saves them to:

`docs/evaluation_results.txt`

The current evaluation includes performance measurements and qualitative recommendation examples. It does not yet calculate formal ranking-accuracy metrics such as Precision@K or Recall@K.

## Project Structure

```text
MovieRecommendationSystem/
├── .gitignore
├── README.md
├── app.py
├── requirements.txt
│
├── data/
│   └── movies_filtered.csv
│
├── docs/
│   ├── class_diagram.puml
│   ├── component.puml
│   ├── evaluation_results.txt
│   ├── sequence_description.puml
│   ├── sequence_title.puml
│   ├── use_case.puml
│   └── use_case_detail.puml
│
├── scripts/
│   ├── evaluate.py
│   └── prepare_dataset.py
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   └── recommender.py
│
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

## Run the Application

From the project root:

```bash
python -m streamlit run app.py
```

Open the local URL provided by Streamlit, usually:

```text
http://localhost:8501
```

**Note:** Movie recommendations are calculated locally from the CSV dataset. Poster images are loaded from the TMDB image CDN, so an internet connection is needed for posters to appear.

## Run Tests

Run the automated test suite:

```bash
python -m pytest -v
```

The tests use a small synthetic dataset generated through Pytest fixtures. They cover:

- Data loading and missing-file handling
- Runtime and release-year cleaning
- Metadata list splitting
- Text-feature construction
- Title search
- Recommendation ranking
- Genre, year, and rating filters
- Recommendation explanations

The tests do not require the full movie dataset to run.

## Scope and Limitations

- English descriptions are the intended input for text-based recommendations.
- Similarity is based on textual features, not deep semantic understanding.
- The system does not implement collaborative filtering or recommendations based on user watch history.
- The project does not require a database or an external AI service.
- Poster availability depends on the source poster path and internet connectivity.

## Academic Context

An individual academic project developed as part of a university Software Engineering course.

The project focuses on data preparation, object-oriented Python, content-based recommendation, Streamlit interface development, UML documentation, and automated testing.

## Repository

[alqadhi27/MovieRecommendationSystem](https://github.com/alqadhi27/MovieRecommendationSystem)
