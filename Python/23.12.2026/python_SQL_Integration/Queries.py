from Sql_connector import get_connection
conn = get_connection()

cursor = conn.cursor()

cursor.execute("create database if not exists company_db") #create database
cursor.execute("use company_db") # set the database to use

create_table_query = """
# create table Employees (
#     employee_id int primary key auto_increment,
#     first_name varchar(30) not null,
#     last_name varchar(30) not null,
#     email varchar(50) unique not null,
#     phone_number varchar(15),
#     hire_date date not null,
#     salary decimal(10,2) not null
# )"""

cursor.execute(create_table_query) # create table

# insert values into the table
insert_query = "insert into employees (employee_id, first_name, last_name, email, phone_number, hire_date, salary) values(%s, %s, %s, %s, %s, %s, %s)"
employee_data = [
    (101, "Karthik", "Subramanian", "karthik.s@company.com", "9840112233", "2026-12-23", 65000.00),
    (102, "Priya", "Nair", "priya.nair@company.com", "9840223344", "2026-12-20", 58000.00),
    (103, "Arun", "Kumar", "arun.kumar@company.com", "9840334455", "2026-11-15", 72000.00),
    (104, "Divya", "Menon", "divya.menon@company.com", "9840445566", "2026-10-04", 61000.00),
    (105, "Suresh", "Babu", "suresh.babu@company.com", "9840556677", "2026-09-18", 54000.00),
    (106, "Meena", "Rajan", "meena.rajan@company.com", "9840667788", "2026-08-22", 56000.00),
    (107, "Vikram", "Sundar", "vikram.s@company.com", "9840778899", "2026-07-11", 75000.00),
    (108, "Anitha", "Krishnan", "anitha.k@company.com", "9840889900", "2026-06-30", 59000.00),
    (109, "Rajesh", "Kannan", "rajesh.k@company.com", "9840990011", "2026-05-19", 68000.00),
    (110, "Kavitha", "Selvam", "kavitha.s@company.com", "9841001122", "2026-04-25", 52000.00),
    (111, "Deepak", "Natarajan", "deepak.n@company.com", "9841112233", "2026-03-14", 63000.00),
    (112, "Sneha", "Murugan", "sneha.m@company.com", "9841223344", "2026-02-09", 55000.00),
    (113, "Manoj", "Prabhu", "manoj.p@company.com", "9841334455", "2026-01-27", 51000.00),
    (114, "Lakshmi", "Narayanan", "lakshmi.n@company.com", "9841445566", "2025-12-12", 60000.00),
    (115, "Praveen", "Raj", "praveen.raj@company.com", "9841556677", "2025-11-03", 71000.00)
]

cursor.executemany(insert_query,employee_data) # insert multiple records
conn.commit()