# BookBuddy - Book Recommendation System

BookBuddy is a Python-based book recommendation application that uses TF-IDF and cosine similarity to find books that share similar titles, authors, categories, and descriptions. It includes both a Streamlit chat interface and a command-line interface.

## Features

- Recommend up to five books similar to a selected book
- Search for books by genre
- Search for books by author
- Find a book by title or keyword through the chat interface
- Display title, author, category, description, and similarity score
- Handle missing author, category, and description values

## Technology

- Python
- pandas
- scikit-learn
- Streamlit

## Dataset

The application reads `data.csv`, a collection of 6,810 books. Each record includes fields such as:

- ISBN
- Title and subtitle
- Author
- Category
- Description
- Publication year
- Average rating
- Page count
- Ratings count

## Installation

Run the following commands from the project directory.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pandas scikit-learn streamlit
```

Keep `data.csv` in the same directory as `app.py`, `main.py`, and `recommendation.py`.

## Run the Streamlit Application

```powershell
streamlit run app.py
```

Open the local URL shown in the terminal. Then:

- Enter a genre such as `fantasy`, `mystery`, or `romance`
- Enter an author name
- Enter a book title or type part of a title to receive recommendations

## Run the Command-Line Application

```powershell
python main.py
```

Enter a book title when prompted. If multiple books have the same title, the program asks you to select one.

## How It Works

The recommendation engine combines each book's title, author, category, and description into a text feature. It converts these features with `TfidfVectorizer`, calculates cosine similarity, and combines content similarity with category similarity:

- 70% overall text similarity
- 30% category similarity

The system removes the selected book and duplicate titles, then returns up to five recommendations.

## Project Structure

```text
app.py             Streamlit chat interface
main.py            Interactive command-line interface
recommendation.py  Recommendation and search functions
data.csv           Book dataset
README.md          Project documentation
```
