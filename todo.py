todos = []


def add_todo(task):
    todos.append({"task": task, "done": False})


def complete_todo(index):
    if 0 <= index < len(todos):
        todos[index]["done"] = True
        return True
    return False


def show_todos():
    if not todos:
        print("No tasks yet.")
        return

    for index, todo in enumerate(todos, start=1):
        status = "done" if todo["done"] else "pending"
        print(f"{index}. {todo['task']} ({status})")


if __name__ == "__main__":
    add_todo("Learn Python")
    add_todo("Create an HTML page")
    complete_todo(0)
    show_todos()
