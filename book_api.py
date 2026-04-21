# simple in-memory "database"
books = []
next_id = 1


# CREATE
def create_book(book_name, author, publisher):
    global next_id
    book = {
        "id": next_id,
        "book_name": book_name,
        "author": author,
        "publisher": publisher
    }
    books.append(book)
    next_id += 1
    return book


# READ ALL
def get_books():
    return books


# READ ONE
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return {"error": "Book not found"}


# UPDATE
def update_book(book_id, book_name=None, author=None, publisher=None):
    for book in books:
        if book["id"] == book_id:
            if book_name:
                book["book_name"] = book_name
            if author:
                book["author"] = author
            if publisher:
                book["publisher"] = publisher
            return book
    return {"error": "Book not found"}


# DELETE
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted"}
    return {"error": "Book not found"}


# --- Example usage (simulating API calls) ---
if __name__ == "__main__":
    print("Creating books...")
    create_book("1984", "George Orwell", "Secker & Warburg")
    create_book("The Hobbit", "J.R.R. Tolkien", "Allen & Unwin")

    print("\nAll books:")
    print(get_books())

    print("\nGet book with id=1:")
    print(get_book(1))

    print("\nUpdate book id=1:")
    print(update_book(1, author="Orwell"))

    print("\nDelete book id=2:")
    print(delete_book(2))

    print("\nFinal list:")
    print(get_books())
