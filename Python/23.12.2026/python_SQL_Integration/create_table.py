from Sql_connector import get_connection
conn = get_connection()
cursor = conn.cursor()

create_table = """
create table if not exists users(
    id int primary key auto_increment,
    name varchar(255) not null,
    email varchar(255) not null unique,
    password varchar(255) not null
)
"""
cursor.execute(create_table)

conn.commit()
conn.close()