import streamlit as st
from recommendation import books, find_books_by_genre, recommend_similar_books, find_books_by_author

st.title("Book Recommendation System")
st.subheader("Chat with BookBuddy 📚")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hey there! Welcome to BookBuddy 📚✨ I'm here to help you discover your next favourite book! Tell me a genre, an author, or a book you enjoyed."
        }
    ]

user_message = st.chat_input("What kind of book are you looking for?")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_message:

    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    genres = ["fantasy", "mystery", "horror",
              "adventure", "romance", "history"]

    found_genres = []

    for genre in genres:
        if genre in user_message.lower():
            found_genres.append(genre)

    found_author = None

    for author in books["authors"].unique():

        if author.lower() in user_message.lower():
            found_author = author
            break

    if found_author:

        results = find_books_by_author(found_author)

        reply = f"Here are some books by {found_author}: 📚"

        for _, book in results.iterrows():
            reply += f"\n\n📖 **{book['title']}**"
            reply += f"\nAuthor: {book['authors']}"


    elif found_genres:

        results = find_books_by_genre(found_genres)

        if results.empty:
            reply = "I couldn't find books matching those genres."

        else:
            genre_names = " and ".join(found_genres)

            reply = f"Ooh, {genre_names}! Here are some books you might enjoy: 📚"

            for _, book in results.iterrows():
                reply += f"\n\n📖 **{book['title']}**"
                reply += f"\nAuthor: {book['authors']}"
                reply += f"\nCategory: {book['categories']}"


    else:

        similar_books = recommend_similar_books(user_message)

        if similar_books is None:
            reply = "I couldn't find that book. Try another title! 📚"

        else:
            reply = "If you enjoyed that book, you might like these: 📚"

            for index, score in similar_books:
                book = books.iloc[index]

                reply += f"\n\n📖 **{book['title']}**"
                reply += f"\nAuthor: {book['authors']}"


    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.rerun()
