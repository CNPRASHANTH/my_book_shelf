from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({'message': 'Welcome to the book shelf API!',
                    'endpoints' : {
                        'GET /books' : 'List all books',
                        'GET /books/<id>' : 'Get a specific book',
                        'POST /books' : 'Add a new book',
                        'PUT /books/<id>' : 'Update a book',
                        'DELETE /books/<id>' : 'Delete a book'
                    }})

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    result = [book for book in books if book.get('id') == book_id]
    if result:
        return jsonify(result)
    else:
        return jsonify({'error': 'Book not found'}), 404

@app.route('/books', methods=['POST'])
def add_book():
    global next_id
    data = request.get_json()
    if not data or not all(k in data for k in ('title', 'author', 'year')):
        return jsonify({'error': 'Invalid input'}), 400
    new_book = {
        'id': next_id,
        'title': data['title'],
        'author': data['author'],
        'year': data.get('year')
    }
    books.append(new_book)
    next_id += 1
    return jsonify(new_book), 201

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books
    books = [book for book in books if book.get('id') != book_id]
    return jsonify({'message': 'Book deleted successfully'})

@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json()
    for book in books:
        if book.get('id') == book_id:
            book['title'] = data.get('title', book['title'])
            book['author'] = data.get('author', book['author'])
            book['year'] = data.get('year', book['year'])
            return jsonify(book)
    return jsonify({'error': 'Book not found'}), 404

books = [{'id': 1, 'title': '1984', 'author': 'George Orwell', 'year': 1948},
         {'id': 2, 'title': 'The power of your subconscious mind', 'author': 'James', 'year': 2000},
         {'id': 3, 'title': 'The Great Gatsby', 'author': 'F. Scott Fitzgerald', 'year': 1925}]

next_id = 4