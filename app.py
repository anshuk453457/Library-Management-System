
import streamlit as st
import json
import os

FILE = "books.json"

st.set_page_config(
    page_title="Library Management System",
    page_icon="📚",
    layout="centered"
)

# Load books
def load_books():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save books
def save_books(books):
    with open(FILE, "w") as f:
        json.dump(books, f, indent=4)

books = load_books()

st.title("📚 Library Management System")
st.write("Manage your library books easily.")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Home", "Add Book", "View Books",
     "Search Book", "Issue Book", "Return Book"]
)

# Home
if menu == "Home":
    st.subheader("Welcome to Library Management System")
    st.write("This project helps manage library books.")
    st.info(f"Total Books: {len(books)}")

# Add Book
elif menu == "Add Book":
    st.subheader("Add New Book")

    with st.form("add_form"):
        book_id = st.text_input("Book ID")
        name = st.text_input("Book Name")
        author = st.text_input("Author Name")
        submit = st.form_submit_button("Add Book")

    if submit:
        if not book_id or not name or not author:
            st.warning("Please fill all fields.")
        elif any(b["id"] == book_id for b in books):
            st.error("Book ID already exists!")
        else:
            books.append({
                "id": book_id,
                "name": name,
                "author": author,
                "issued": False
            })
            save_books(books)
            st.success("Book added successfully!")

# View Books
elif menu == "View Books":
    st.subheader("All Books")

    if books:
        for book in books:
            status = "Issued" if book["issued"] else "Available"

            st.write(f"**Book ID:** {book['id']}")
            st.write(f"**Book Name:** {book['name']}")
            st.write(f"**Author:** {book['author']}")
            st.write(f"**Status:** {status}")
            st.divider()
    else:
        st.info("No books available.")

# Search Book
elif menu == "Search Book":
    st.subheader("Search Book")

    search = st.text_input("Enter Book Name")

    if search:
        found = [
            b for b in books
            if search.lower() in b["name"].lower()
        ]

        if found:
            for book in found:
                st.success(f"Found: {book['name']}")
                st.write("Book ID:", book["id"])
                st.write("Author:", book["author"])
        else:
            st.error("Book not found!")

# Issue Book
elif menu == "Issue Book":
    st.subheader("Issue a Book")

    available = [b for b in books if not b["issued"]]

    if available:
        selected = st.selectbox(
            "Select Book",
            available,
            format_func=lambda b: b["id"] + " - " + b["name"]
        )

        if st.button("Issue Book"):
            selected["issued"] = True
            save_books(books)
            st.success("Book issued successfully!")
            st.rerun()
    else:
        st.info("No available books.")

# Return Book
elif menu == "Return Book":
    st.subheader("Return a Book")

    issued = [b for b in books if b["issued"]]

    if issued:
        selected = st.selectbox(
            "Select Book",
            issued,
            format_func=lambda b: b["id"] + " - " + b["name"]
        )

        if st.button("Return Book"):
            selected["issued"] = False
            save_books(books)
            st.success("Book returned successfully!")
            st.rerun()
    else:
        st.info("No issued books.")
