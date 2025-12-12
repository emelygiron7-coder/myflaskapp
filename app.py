from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Temporary "database"
posts = []
next_id = 1

TOPICS = ["Makeup", "Skincare", "Hair", "Fragrance", "Trends"]

@app.route("/")
def index():
    return render_template("index.html", posts=posts)

@app.route("/add_post", methods=["GET", "POST"])
def add_post():
    global next_id

    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        topic = request.form["topic"]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

        new_post = {
            "id": next_id,
            "title": title,
            "content": content,
            "topic": topic,
            "timestamp": timestamp
        }

        posts.append(new_post)
        next_id += 1

        return redirect(url_for("index"))

    return render_template("add_post.html", topics=TOPICS)

@app.route("/post/<int:post_id>")
def view_post(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    return render_template("view_post.html", post=post)

# -----------------------------
# ADD THESE ROUTES ABOVE MAIN
# -----------------------------

@app.route("/page1")
def page1():
    return render_template("page1.html")

import csv

@app.route("/page2")
def page2():
    rows = []
    with open("data/most_used_beauty_cosmetics_products_extended.csv", newline="") as file:
        reader = csv.reader(file)
        
        for row in reader:
            # Keep only product name, brand, number of reviews
            filtered = [row[0], row[1], row[3]]
            rows.append(filtered)

    # Keep header + first 5 rows
    limited_rows = rows[:6]

    return render_template("page2.html", rows=limited_rows)

# -----------------------------
# START FLASK SERVER
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)