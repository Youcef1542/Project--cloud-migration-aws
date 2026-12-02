
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

employees = [
    {"name": "Adam Martin", "department": "IT"},
    {"name": "Sarah Bernard", "department": "Finance"},
    {"name": "Thomas Robert", "department": "HR"}
]


@app.route("/")
def index():
    return render_template("index.html", employees=employees)


@app.route("/add", methods=["POST"])
def add_employee():
    name = request.form["name"]
    department = request.form["department"]

    employees.append({
        "name": name,
        "department": department
    })

    return redirect(url_for("index"))


@app.route("/delete/<int:employee_id>", methods=["POST"])
def delete_employee(employee_id):
    if 0 <= employee_id < len(employees):
        employees.pop(employee_id)

    return redirect(url_for("index"))


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
