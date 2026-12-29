import sqlite3

def get_conn():
    conn = sqlite3.connect("datebase.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

conn = get_conn()
cursor = conn.cursor()
cursor.execute("""
        CREATE TABLE IF NOT EXISTS groups(
        id INTEGER PRIMARY KEY, 
        name TEXT NOT NULL UNIQUE
        )     
""")

cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        group_id INTEGER NOT NULL, 
        FOREIGN KEY (group_id) REFERENCES groups(id)
        )
""")

conn.commit()
cursor.close()

prompt = ("\nStudent Manager\n"
          "Выберите действие\n"
          "1. Добавить студента\n"
          "2. Удалить студента\n"
          "3. Добавить группу\n"
          "Ввод: ")
while True:
    try:
        choice = int(input(prompt))
    except ValueError:
        print("Введите число")
        continue
    if  choice == 0:
        break
    elif choice == 1:
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM groups")
        cnt_groups = cursor.fetchone()
        if not cnt_groups[0]:
            print("Создайте группу")
            conn.close()
            continue
        name = input("Введите имя студента: ")
        age = int(input("Введите возраст студента: "))
        cursor.execute("SELECT id, name FROM groups")
        for group_id, group_name in cursor.fetchall():
            print(f"{group_id}. {group_name}")

        while True:
            group_id = input("Введите id группы: ")
            cursor.execute("SELECT id FROM groups WHERE id = ?", (group_id,))
            group = cursor.fetchone()
            if group is None:
                print("Группа с таким ID не найдена.")
                continue
            break

        cursor.execute(
            "INSERT INTO students (name, age, group_id) VALUES (?, ?, ?)",
            (name, age, group[0])
        )
        conn.commit()
        conn.close()

    elif choice == 2:
        id = int(input("Введите id: "))
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM students WHERE id = ?", (id,))
        name = cursor.fetchone()
        if not name[0]:
            print("Неверный id")
            conn.close()
            continue
        cursor.execute("DELETE FROM students WHERE id = ?",(id,))
        conn.commit()
        conn.close()
        print(f"Студент: {name[0]} удален")
    elif choice == 3:
        name = input("ВВедите название группы: ")
        conn = get_conn()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO groups (name) VALUES (?)", (name,))
        conn.commit()
        cursor.close()
    else:
        print("Введите правильную команду: 1 или 2")
        continue