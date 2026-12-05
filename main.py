from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
books = pd.read_csv("data.csv")

# print(books.shape)
books["authors"] = books["authors"].fillna("Unknown Author")
books["authors"] = books["authors"].replace("", "Unknown Author")
books["categories"] = books["categories"].fillna("Unknown Category")
books["description"] = books["description"].fillna("")
books["description"] = books["description"].replace("Unknown Description", "")

books["clean_categories"] = books["categories"].str.lower()

books["clean_categories"] = books["clean_categories"].replace(
    ["fiction", "juvenile fiction", "unknown category"], ""
)

# Combine book information
books["combined_features"] = (books["title"] + " " + books["authors"] + " " + books["categories"] + " " + books["description"])

# print(books["combined_features"].head(1))
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(books["combined_features"])

# print(tfidf_matrix.shape)
similarity = cosine_similarity(tfidf_matrix)

# Category similarity
category_tfidf = TfidfVectorizer()
category_matrix = category_tfidf.fit_transform(books["clean_categories"])

category_similarity = cosine_similarity(category_matrix)

# print(similarity.shape)
def recommend_books(book_title):

    # Find the book's index
    matches = books[books["title"].str.lower() == book_title.lower()]

    if matches.empty:
        print("Book not found!")
        return

    if len(matches) > 1:
        print("Multiple books found:")

        for i, row in enumerate(matches.itertuples(), start=1):
            print(i, row.title, "-", row.authors)

        choice = int(input("Select a book number: "))

        index = matches.index[choice - 1]
    else:
        index = matches.index[0]


    # Get similarity scores
    scores = list(enumerate(
    0.7 * similarity[index] +
    0.3 * category_similarity[index]
    ))

    # Sort books by similarity
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    # Get the top 5 similar books
    recommended = []
    seen_titles = [books.iloc[index]["title"]]

    for i, score in scores:
        title = books.iloc[i]["title"]

        if title not in seen_titles:
            recommended.append((i, score))
            seen_titles.append(title)

        if len(recommended) == 5:
            break

    scores = recommended

    # Display recommendations
    for i in scores:
        book = books.iloc[i[0]]

        print("\nTitle:", book["title"])
        print("Author:", book["authors"])
        print("Category:", book["categories"])
        print("Similarity Score:", round(i[1], 3))
        print("Description:", book["description"][:300])
        print("-" * 50)

book_name = input("Enter a book title: ")
recommend_books(book_name)
