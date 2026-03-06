import os, json

filename = "todo.json"

if not os.path.exists(filename):
    with open(filename, "w") as f:
        json.dump([], f)

with open(filename, "r") as f:
    todos = json.load(f)


def saveFile():
    with open(filename, "w") as f:
        json.dump(todos, f)


def display():
    print("=======Todo List=======")

    for i, todo in enumerate(todos, start=1):
        print(f"{i}. Title: {todo['title']}")
        print(f"Description: {todo['description']}")
        print("-------------------------------")


def add():
    title = input("Enter Title: ").strip()
    desc = input("Enter Description: ").strip()

    if title != "" and desc != "":
        todo = {"title": title, "description": desc}
        todos.append(todo)
        saveFile()
        print("Operation Succesfull.")
    else:
        print("** Field can't be empty.")


def update():
    sno = int(input("Enter Todo Number you want to update: "))
    if 1 <= sno <= len(todos):
        title = input("Enter Title: ").strip()
        desc = input("Enter Description: ").strip()

        if title != "" and desc != "":
            todos[sno - 1]["title"] = title
            todos[sno - 1]["description"] = desc
            saveFile()
            print("Update Succesfull.")
        else:
            print("** Field can't be empty.")
        return
    print("No such Todo Found.")


def delete():
    sno = int(input("Enter Todo Number you want to delete: "))

    if 1 <= sno <= len(todos):
        del todos[sno - 1]
        saveFile()
        print("Deleted Succesfully.")
    else:
        print("No such Todo Found.")


print("\nEnter 'q' to Quit program.")
print("_______________________________")


while True:
    print("\n1. Display Todos\n2. Add Todo\n3. Update Todo\n4. Delete Todo")
    choice = input("Select a number:")

    match choice:
        case "1":
            display()
        case "2":
            add()
        case "3":
            update()
        case "4":
            delete()
            pass
        case "q":
            exit()
        case _:
            print("Invalid input, try again.")
