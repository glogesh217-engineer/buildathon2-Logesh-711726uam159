from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

tasks = []

PAGE = """
<!doctype html>
<title>My To-Do List</title>
<h1>My To-Do List</h1>

<form method="post">
    <input name="task" placeholder="Enter a task" required>
    <button type="submit">Add task</button>
</form>

<ul>
{% for task in tasks %}
    <li>
        {% if task.done %}<s>{{ task.text }}</s>{% else %}{{ task.text }}{% endif %}
        <a href="{{ url_for('toggle_task', task_id=loop.index0) }}">
            {% if task.done %}Undo{% else %}Complete{% endif %}
        </a>
    </li>
{% else %}
    <li>No tasks yet. Add one above!</li>
{% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        text = request.form.get("task", "").strip()
        if text:
            tasks.append({"text": text, "done": False})
        return redirect(url_for("home"))

    return render_template_string(PAGE, tasks=tasks)

@app.route("/toggle/<int:task_id>")
def toggle_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = not tasks[task_id]["done"]
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)