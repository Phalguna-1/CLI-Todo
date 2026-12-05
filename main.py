from db_control import *

while True:
    a = input()
    if a == "-h":
        print("add <task_name> -> add a new task")
        print("update <task_id> name <new_task_name> -> update the name of a task")
        print("update <task_id> desc <new_task_description> -> update the description of a task")
        print("delete <task_id> -> delete a task")
        print("mark-done <task_id> -> mark a task as done")
        print("mark-in-progress <task_id> -> mark a task as in progress")
        print("list -> list all tasks")
        print("-q -> quit the program")
    if a == "-q":
        break
    if a.startswith("add"):
        add_task(" ".join(a.split()[1:]))  
    if a.startswith("update"):
        update_task(" ".join(a.split()[1:]))
    if a.startswith("delete"):
        delete_task(a.split()[1])
    if a.startswith("mark-done"):
        mark_done(a.split()[1])
    if a.startswith("mark-in-progress"):
        mark_progress(a.split()[1])
    if a.startswith("list"):
        list_content()

conn.close()
