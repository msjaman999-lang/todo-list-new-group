# Add a new task
def add_task(tasks, task):
    task = task.strip()

    if not task:
        return False

    tasks.append(task)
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
        result.append("{}. {}".format(i, task))

    return "\n".join(result)