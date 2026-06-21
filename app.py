from flask import Flask, request
import json


app = Flask(__name__)

def save_books(books):
    with open("books.json", "w") as file:
        json.dump(books, file)

@app.route("/")
def home ():
    return {"title": "It", "author": "Stephen King"}

@app.route("/books", methods = (["POST"]))
def create_books():
    book = request.get_json()
    
    save_books(book)
    return book

   



