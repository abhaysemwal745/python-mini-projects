import os, json

filename = "todo.json"

if not os.path.exists(filename):
    with open(filename, "w") as f:
        json.dump([], f)

with open(filename, "r") as f:
    todos = json.load(f)


def display(todos):
    with open(filename, "w") as f:
        json.dump(todos, f)

    print("=======Todo List=======")
    for todo in todos:

        print(
            f"{todos.index(todo)+1}.Title: {todo['title']} \nDescription: {todo['description']}"
        )
        print("-------------------------------")


print("\nEnter 'q or Q' to Quit program.")
print("_______________________________")


while True:

    title = input("Enter Title: ").strip()
    if title == "q" or title == "Q":
        break

    desc = input("Enter Description: ").strip()
    if desc == "q" or desc == "Q":
        break

    if title != "" and desc != "":
        todo = {"title": title, "description": desc}
        todos.append(todo)
    else:
        print("** Field can't be empty.")

    display(todos)
