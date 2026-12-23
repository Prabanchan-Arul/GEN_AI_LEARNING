from Sql_connector import get_connection
conn = get_connection()
if conn.is_connected():
    print("connected successfully")
else:
    print("connection failed")