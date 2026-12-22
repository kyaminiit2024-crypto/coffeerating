# Coffee Rating Application

A voting app built with Flask and SQLite. Every click on Vote adds one vote to the database.

## Features
- 5 coffees stored in a SQLite table (id, name, votes)
- GET /items lists the coffees
- POST /items/<id>/vote adds one vote
- Votes are updated in SQL (UPDATE items SET votes = votes + 1 WHERE id = ?)
- List is sorted by votes and the leader is highlighted
- Voting for an item that does not exist returns 404

## Setup
1. Install Python 3.
2. Install Flask:
   pip install flask

## Run
1. Open terminal in this folder.
2. Run:
   python app.py
3. Open http://127.0.0.1:5000 in your browser.

## Screenshot
![Screenshot](screenshot.png)