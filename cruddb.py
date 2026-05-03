import mysql.connector
from mysql.connector import Error

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="2505",
        database="crud_db"
    )

def create_user():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        print("\n---- Enter User Details ----")
        username = input("Enter username: ")
        password = input("Enter password: ")

        query = "INSERT INTO users (username, password) VALUES (%s, %s)"
        cursor.execute(query, (username, password))
        conn.commit()

        print("User added successfully!")

    except Error as e:
        print("Error:", e)
    finally:
        if conn and conn.is_connected():
            conn.close()


def view_users():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()

        print("\n---- User List ----")
        for row in rows:
            print(f"ID: {row[0]}, Username: {row[1]}")

    except Error as e:
        print("Error:", e)
    finally:
        if conn and conn.is_connected():
            conn.close()


def update_user():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        user_id = input("Enter user ID: ")
        username = input("Enter new username: ")
        password = input("Enter new password: ")

        query = "UPDATE users SET username=%s, password=%s WHERE id=%s"
        cursor.execute(query, (username, password, user_id))
        conn.commit()

        if cursor.rowcount > 0:
            print("User updated!")
        else:
            print("No user found with that ID.")

    except Error as e:
        print("Error:", e)
    finally:
        if conn and conn.is_connected():
            conn.close()


def delete_user():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        user_id = input("Enter user ID to delete: ")

        query = "DELETE FROM users WHERE id=%s"
        cursor.execute(query, (user_id,))
        conn.commit()

        if cursor.rowcount > 0:
            print("User deleted!")
        else:
            print("No user found with that ID.")

    except Error as e:
        print("Error:", e)
    finally:
        if conn and conn.is_connected():
            conn.close()

 
while True:
    print("\n---- MENU ----")
    print("1. Create User")
    print("2. View Users")
    print("3. Update User")
    print("4. Delete User")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_user()
    elif choice == "2":
        view_users()
    elif choice == "3":
        update_user()
    elif choice == "4":
        delete_user()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
        
echo "# crud" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/monishaaripraba-a11y/crud.git
git push -u origin main