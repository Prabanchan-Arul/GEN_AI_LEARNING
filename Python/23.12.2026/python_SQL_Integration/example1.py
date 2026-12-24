import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv(".env.music")

def get_connection():
    conn = mysql.connector.connect(
        host = os.getenv("db_host"),
        user = os.getenv("db_user"),
        password = os.getenv("db_password"),
        database = os.getenv("db_database")
    )
    return conn

conn = get_connection()
cursor = conn.cursor()

print("select a song category from the below list")
print("1. Pop")
print("2. Rock")
print("3. Melody")
choice = input("Enter your choice (1-3): ")

# conditional statements to handle different choices
if choice == "1":
    selected_category = "Pop"
elif choice == "2":
    selected_category = "Rock"
elif choice == "3":
    selected_category = "Melody"
else:
    selected_category = None
    print("Invalid choice!")

if selected_category:
    query = "select title, artist from songs where category = %s"
    cursor.execute(query, (selected_category,))
    result = cursor.fetchall()

    print(f"\n--- {selected_category} Songs ---")
    if result:
        for title, artist in result:
            print(f"- {title} by {artist}")
    else:
        print("No songs found in this category.")

conn.commit()
conn.close()