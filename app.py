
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


# Add Multiple Books
elif menu == "Add Book":
    st.subheader("Add Multiple Books")

    st.write("Enter one book per line:")
    st.caption("Format: Book ID, Book Name, Author Name")

    book_data = st.text_area(
        "Enter Book Details",
        placeholder="101, Python Programming, John\n102, Data Science, Mark\n103, DBMS, Korth"
    )

    if st.button("Add All Books"):
        added = 0
        errors = []

        for line in book_data.strip().split("\n"):
            if not line.strip():
                continue

            parts = [x.strip() for x in line.split(",", 2)]

            if len(parts) != 3 or not all(parts):
                errors.append(f"Invalid entry: {line}")
                continue

            book_id, name, author = parts

            if any(b["id"] == book_id for b in books):
                errors.append(f"Book ID {book_id} already exists")
                continue

            books.append({
                "id": book_id,
                "name": name,
                "author": author,
                "issued": False
            })

            added += 1

        save_books(books)

        st.success(f"{added} books added successfully!")

        for error in errors:
            st.warning(error)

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
    st.header("Issue Book")

    book_id = st.text_input("Enter Book ID")

    if st.button("Issue Book"):
        found = False

        for book in books:
            if str(book["id"]).strip() == book_id.strip():
                found = True

                if book["issued"]:
                    st.warning("Book is already issued!")
                else:
                    book["issued"] = True
                    save_books(books)
                    st.success("Book issued successfully!")
                    st.rerun()
                break

        if not found:
            st.error("Book not found!")

# Return Book
elif menu == "Return Book":
    st.header("Return Book")

    book_id = st.text_input("Enter Book ID")

    if st.button("Return Book"):
        found = False

        for book in books:
            if str(book["id"]).strip() == book_id.strip():
                found = True

                if book["issued"]:
                    book["issued"] = False
                    save_books(books)
                    st.success("Book returned successfully!")
                    st.rerun()
                else:
                    st.warning("This book is not issued!")
                break

        if not found:
            st.error("Book not found!")