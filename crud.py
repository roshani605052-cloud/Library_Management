from sqlalchemy.orm import Session
from models import Book
from schemas import BookCreate


def create_book(db: Session, book: BookCreate):
    new_book = Book(
        title=book.title,
        author=book.author,
        price=book.price
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def get_books(db: Session):
    return db.query(Book).all()


def delete_book(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()

    if book:
        db.delete(book)
        db.commit()
        return {
            "message": "Book deleted successfully"
        }

    return {
        "message": "Book not found"
    }


def update_book(db: Session, book_id: int, book: BookCreate):
    existing_book = db.query(Book).filter(Book.id == book_id).first()

    if existing_book:
        existing_book.title = book.title
        existing_book.author = book.author
        existing_book.price = book.price

        db.commit()
        db.refresh(existing_book)

        return existing_book

    return {
        "message": "Book not found"
    }