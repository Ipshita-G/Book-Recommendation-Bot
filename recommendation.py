import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

books = pd.read_csv("data.csv")

books["authors"] = books["authors"].fillna("Unknown Author")
books["authors"] = books["authors"].replace("", "Unknown Author")
books["categories"] = books["categories"].fillna("Unknown Category")
books["description"] = books["description"].fillna("")
books["description"] = books["description"].replace("Unknown Description", "")

books["clean_categories"] = books["categories"].str.lower()

books["clean_categories"] = books["clean_categories"].replace(
    ["fiction", "juvenile fiction", "unknown category"], ""
)

books["combined_features"] = (
    books["title"] + " " +
    books["authors"] + " " +
    books["categories"] + " " +
    books["description"]
)

tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(books["combined_features"])
similarity = cosine_similarity(tfidf_matrix)

category_tfidf = TfidfVectorizer()
category_matrix = category_tfidf.fit_transform(books["clean_categories"])
category_similarity = cosine_similarity(category_matrix)

def recommend_books(index):

    scores = list(enumerate(
        0.7 * similarity[index] +
        0.3 * category_similarity[index]
    ))

    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommended = []
    seen_titles = [books.iloc[index]["title"]]

    for i, score in scores:
        title = books.iloc[i]["title"]

        if title not in seen_titles:
            recommended.append((i, score))
            seen_titles.append(title)

        if len(recommended) == 5:
            break

    return recommended

def find_books_by_genre(genres):

    matches = books[
        books["categories"].str.contains(
            genres[0], case=False, na=False
        )
    ]

    for genre in genres[1:]:
        matches = matches[
            matches["categories"].str.contains(
                genre, case=False, na=False
            )
        ]

    return matches.head(5)

def find_book(message):

    message = message.lower()

    for index, book in books.iterrows():

        title = book["title"].lower()

        if title in message:
            return books.loc[[index]]

    for word in message.split():

        if len(word) > 3:

            matches = books[
                books["title"].str.contains(
                    word, case=False, na=False, regex=False
                )
            ]

            if not matches.empty:
                return matches

    return books.iloc[0:0]

def recommend_similar_books(message):

    matches = find_book(message)

    if matches.empty:
        return None

    index = matches.index[0]

    return recommend_books(index)

def find_books_by_author(author):

    matches = books[
        books["authors"].str.contains(
            author, case=False, na=False, regex=False
        )
    ]

    return matches.head(5)