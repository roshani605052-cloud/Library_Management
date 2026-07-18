from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
from models import Book
import crud
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI()

templates = Jinja2Templates(directory="templates")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/add-book", response_class=HTMLResponse)
def add_book_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="add_book.html"
    )


@app.get("/view-books", response_class=HTMLResponse)
def view_books(request: Request, db: Session = Depends(get_db)):
    books = crud.get_books(db)
    return templates.TemplateResponse(
        request=request,
        name="books.html",
        context={"books": books}
    )


# -------- EDIT PAGE --------

@app.get("/edit-book/{book_id}", response_class=HTMLResponse)
def edit_book_page(book_id: int, request: Request, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()

    return templates.TemplateResponse(
        request=request,
        name="edit_book.html",
        context={"book": book}
    )


# -------- UPDATE BOOK --------

@app.post("/update-book/{book_id}")
def update_book_html(
    book_id: int,
    title: str = Form(...),
    author: str = Form(...),
    price: int = Form(...),
    db: Session = Depends(get_db)
):
    book = schemas.BookCreate(
        title=title,
        author=author,
        price=price
    )

    crud.update_book(db, book_id, book)

    return RedirectResponse(url="/view-books", status_code=303)


# -------- ADD BOOK --------

@app.post("/books")
def add_book(
    title: str = Form(...),
    author: str = Form(...),
    price: int = Form(...),
    db: Session = Depends(get_db)
):
    book = schemas.BookCreate(
        title=title,
        author=author,
        price=price
    )

    crud.create_book(db, book)

    return RedirectResponse(url="/view-books", status_code=303)


# -------- DELETE --------

@app.post("/delete-book/{book_id}")
def delete_book_html(book_id: int, db: Session = Depends(get_db)):
    crud.delete_book(db, book_id)
    return RedirectResponse(url="/view-books", status_code=303)