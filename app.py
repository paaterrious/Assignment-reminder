from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)
assignments = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form["title"]
        due_date = request.form["dueDate"]
        due_date_obj = datetime.strptime(due_date, "%Y-%m-%d")
        days_left = (due_date_obj - datetime.now()).days
        assignments.append({"title": title, "days_left": days_left})
    return render_template("index.html", assignments=assignments)

if __name__ == "__main__":
    app.run(debug=True)