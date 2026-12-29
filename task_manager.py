from datetime import datetime


# Add a new task
def add_task(tasks, task, category, due_date):
    task = task.strip()
    category = category.strip()
    due_date = due_date.strip()

    if not task or not category or not due_date:
        return False

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        return False

    new_task = {
        "task": task,
        "category": category,
        "due_date": due_date
    }

    tasks.append(new_task)
    return True


# Remove a task
def remove_task(tasks, task_number):
    if not isinstance(task_number, int):
        return None

    if 1 <= task_number <= len(tasks):
        return tasks.pop(task_number - 1)

    return None


# Display all tasks
def display_tasks(tasks):
    if not tasks:
        return "No tasks."

    result = ["Tasks:"]

    for i, task in enumerate(tasks, start=1):
        result.append("{}. {}".format(i, task["task"]))
        result.append("   Category: {}".format(task["category"]))
        result.append("   Deadline: {}".format(task["due_date"]))

    return "\n".join(result)


# Search for a task
def search_task(tasks, search_term):
    search_term = search_term.strip().lower()

    if not search_term:
        return []

    results = []

    for task in tasks:
        if search_term in task["task"].lower():
            results.append(task)

    return results


# Edit an existing task
def edit_task(tasks, task_number, new_task, new_category):
    if not isinstance(task_number, int):
        return False

    if task_number < 1 or task_number > len(tasks):
        return False

    new_task = new_task.strip()
    new_category = new_category.strip()

    if not new_task or not new_category:
        return False

    tasks[task_number - 1]["task"] = new_task
    tasks[task_number - 1]["category"] = new_category

    return True