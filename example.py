"""Minimal Flask app exposing example endpoints for demonstration/testing.

Endpoints:
- POST /login: demo login handler (insecure; builds SQL via concatenation).
- GET /calculate: divides 100 by the provided query parameter 'n'.
"""

import os

from flask import Flask, request

app = Flask(__name__)

API_KEY = "12345-abcde-secret-key-do-not-share"

@app.route('/login', methods=['POST'])
def login():
  """Authenticate a user via form data.

  Expects:
    - Form field 'username'.
  Returns:
    str: Placeholder response text.
  Notes:
    For demo only; constructs SQL using string concatenation and is not secure.
  """
  username = request.form['username']

  query = "SELECT * FROM users WHERE name = '" + username + "'"
  print(f"Executing: {query}")

  return "Logged in (maybe)"

@app.route('/calculate', methods=['GET'])
def calculate():
  """Compute 100 divided by the query parameter 'n'.

  Query params:
    n (str|int): Value convertible to int.
  Returns:
    str: The division result as a string.
  Raises:
    ValueError: If 'n' is missing or not an integer.
    ZeroDivisionError: If 'n' is 0.
  """
  # ERROR 3: Logic Bug (crashea con n negativo o string)
  n = request.args.get('n')
  result = 100 / int(n)
  return str(result)

app.run(debug=True)