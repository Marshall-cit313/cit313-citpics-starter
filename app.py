"""CITPics - CIT 313 Bootstrap/Flask assignment starter.

Each page of the site gets a route below. To add a page:
  1. Create templates/<page>.html that starts with {% extends "base.html" %}
  2. Copy one of the routes below, change the URL, function name and template name.
"""
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login")
def login():
    return render_template("login.html")


# TODO: add routes for these pages (one route + one template each):
#   /register  -> register.html
#   /photos    -> photos.html
#   /upload    -> upload.html
#   /photo     -> photo.html   (one photo with its comments and likes)
#   /admin     -> admin.html


if __name__ == "__main__":
    # Codio serves the preview on port 3000, and the app must listen on 0.0.0.0
    app.run(debug=True, host="0.0.0.0", port=3000)
