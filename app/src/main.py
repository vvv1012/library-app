from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg2
import os

app = FastAPI()

def get_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

class Book(BaseModel):
    title: str
    author: str
    year: int

@app.get("/books")
def get_books():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, title, author, year FROM books")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [{"id": r[0], "title": r[1], "author": r[2], "year": r[3]} for r in rows]

@app.post("/books")
def add_book(book: Book):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO books (title, author, year) VALUES (%s, %s, %s) RETURNING id",
        (book.title, book.author, book.year)
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"id": new_id, "title": book.title, "author": book.author, "year": book.year}

@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE books SET title=%s, author=%s, year=%s WHERE id=%s",
        (book.title, book.author, book.year, book_id)
    )
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    conn.commit()
    cur.close()
    conn.close()
    return {"id": book_id, "title": book.title, "author": book.author, "year": book.year}

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM books WHERE id=%s", (book_id,))
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    conn.commit()
    cur.close()
    conn.close()
    return {"detail": "Book deleted"}