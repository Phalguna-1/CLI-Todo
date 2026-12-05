import sqlite3
from datetime import datetime

conn = sqlite3.connect("data.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    task_name TEXT NOT NULL,
    task_description TEXT NOT NULL,
    status INTEGER NOT NULL DEFAULT 0,
    date_of_creation TEXT
);
""")
conn.commit()
def add_task(a):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    b = input("task description:")
    tuple1 = (a,b,False,now)
    cursor.execute(
        """
        INSERT INTO tasks (task_name, task_description, status, date_of_creation)
        VALUES (?, ?, ?, ?)
        """,
        tuple1,
    )
    print("Saving all of the values")
    print("****#####*******")
    conn.commit()

def update_task(a):
    id_ = a.split()[0]
    cmd = a.split()[1]
    updated_ = " ".join(a.split()[2:])
    if cmd == "name":
        cursor.execute(
            """
            UPDATE tasks
            SET task_name = ?
            WHERE id = ?
            """,
            (updated_,id_)
        )
    elif cmd == "desc":
        cursor.execute(
            """
            UPDATE tasks
            SET task_description = ?
            WHERE id = ?
            """,
            (updated_,id_)
        )
    print("Values Updated")
    print("****######****")
    conn.commit()

def delete_task(id_):
    cursor.execute("DELETE FROM tasks WHERE id = ?;",id_)
    print("Deleting task no. ",id_)
    print("****####****")
    conn.commit()

def mark_done(id_):

    cursor.execute(
            """
            UPDATE tasks
            SET status = ?
            WHERE id = ?
            """,
            (1,id_)
        )
    print("Marking done",id_)
    conn.commit()

def mark_progress(id_):

    cursor.execute(
            """
            UPDATE tasks
            SET status = ?
            WHERE id = ?
            """,
            (0,id_)
        )
    print("Marking in progress",id_)
    conn.commit()


def list_content():
    cursor.execute("SELECT * FROM tasks")
    for i in cursor.fetchall():
        print(f"ID: {i[0]}\tTask Name:{i[1]}\nTask Description:{i[2]}",end="\t")
        if i[3] == 0:
            print("Status:in progress",end="\t")
        else:
            print("Status:Done",end="\t")
        print("Date created:",i[4])
        print("\n\n")