from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from app.database import get_db

tasks = Blueprint("tasks", __name__)


@tasks.route("/")
def index():
    db = get_db()
    all_tasks = db.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    return render_template("index.html", tasks=all_tasks)


@tasks.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()

    if not title:
        flash("Task title cannot be empty.")
        return redirect(url_for("tasks.index"))

    db = get_db()
    db.execute(
        "INSERT INTO tasks (title, description) VALUES (?, ?)",
        (title, description)
    )
    db.commit()

    flash("Task added successfully!")
    return redirect(url_for("tasks.index"))


@tasks.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    db = get_db()

    db.execute(
        """UPDATE tasks
           SET completed = CASE WHEN completed = 0 THEN 1 ELSE 0 END
           WHERE id = ?""",
        (task_id,)
    )
    db.commit()

    return redirect(url_for("tasks.index"))


@tasks.route("/edit/<int:task_id>", methods=["POST"])
def edit_task(task_id):
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()

    if not title:
        flash("Task title cannot be empty.")
        return redirect(url_for("tasks.index"))

    db = get_db()

    cursor = db.execute(
        "UPDATE tasks SET title = ?, description = ? WHERE id = ?",
        (title, description, task_id)
    )
    db.commit()

    if cursor.rowcount == 0:
        abort(404)

    flash("Task updated successfully!")
    return redirect(url_for("tasks.index"))


@tasks.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    db = get_db()

    cursor = db.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )
    db.commit()

    if cursor.rowcount == 0:
        abort(404)

    flash("Task deleted successfully!")
    return redirect(url_for("tasks.index"))
