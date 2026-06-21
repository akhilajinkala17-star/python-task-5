s={1,2,3}
s.add(4)
s.remove(4)
print(s)

a={1,2,3}
b={4,5,6}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))


library = {}


# Function to add a new book
def add_book(book_id, title, author, year, genre):
    library[book_id] = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    }
    print(f"Book '{title}' added successfully.")


# Function to remove a book
def remove_book(book_id):
    if book_id in library:
        removed_book = library.pop(book_id)
        print(f"Book '{removed_book['title']}' removed successfully.")
    else:
        print("Book ID not found.")


# Function to search books by title, author, or genre
def search_books(keyword):
    results = []

    for book_id, book in library.items():
        if (keyword.lower() in book["title"].lower() or
            keyword.lower() in book["author"].lower() or
            keyword.lower() in book["genre"].lower()):
            results.append(book)

    if results:
        print("\nSearch Results:")
        for book in results:
            print(book)
    else:
        print("No books found.")


# Function to display all books sorted by title or author
def display_books(sort_by="title"):
    if not library:
        print("Library is empty.")
        return

    books = list(library.values())

    if sort_by == "title":
        books.sort(key=lambda x: x["title"])
    elif sort_by == "author":
        books.sort(key=lambda x: x["author"])

    print(f"\nBooks sorted by {sort_by}:")
    for book in books:
        print(
            f"Title: {book['title']}, "
            f"Author: {book['author']}, "
            f"Year: {book['year']}, "
            f"Genre: {book['genre']}"
        )



print("Initial Library:")
print(library)


# Adding sample books
add_book(1, "The Alchemist", "Paulo Coelho", 1988, "Novel")
add_book(2, "Harry Potter", "J.K. Rowling", 1997, "Fantasy")
add_book(3, "Python Programming", "John Smith", 2020, "Technology")
add_book(4, "The Hobbit", "J.R.R. Tolkien", 1937, "Fantasy")


print("\nLibrary after adding books:")
print(library)


# Display books sorted by title
display_books("title")


# Display books sorted by author
display_books("author")


# Search books
print("\nSearching for Fantasy books:")
search_books("Fantasy")

print("\nSearching for books by Paulo:")
search_books("Paulo")


# Remove a book
print("\nRemoving book with ID 3:")
remove_book(3)


# Display final library
display_books("title")


# Try removing a non-existing book
print("\nRemoving book with ID 10:")
remove_book(10)