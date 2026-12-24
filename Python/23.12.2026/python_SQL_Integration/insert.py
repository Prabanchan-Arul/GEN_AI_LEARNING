from Sql_connector import get_connection
conn = get_connection()
cursor = conn.cursor()

# insert query
insert_query = """
insert into users values(101,"praba","praba@gmail.com","praba@123")
"""
cursor.execute(insert_query)
conn.commit()
conn.close()
print("Table created and data inserted successfully.")