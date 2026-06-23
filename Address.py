import mysql.connector

mydb = mysql.connector.connect(
    host="hostid",
    user="root",
    password="password",
    database="mydatabase"
)

mycursor = mydb.cursor()

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL UNIQUE,
        email VARCHAR(100),
        phone VARCHAR(10),
        address VARCHAR(255)
    )
""")


def add_contact():
    name = input("Name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    address = input("Address: ")

    sql = "INSERT INTO contacts (name, email, phone, address) VALUES (%s, %s, %s, %s)"
    values = (name, email, phone, address)

    try:
        mycursor.execute(sql, values)
        mydb.commit()
        print("Contact added.\n")
    except mysql.connector.Error as err:
        print("Error:", err, "\n")


def view_contacts():
    mycursor.execute("SELECT name, email, phone, address FROM contacts")
    result = mycursor.fetchall()

    if not result:
        print("No contacts found.\n")
    else:
        for row in result:
            print(row[0], row[1], row[2], row[3])
        print()


def search_contact():
    name = input("Search name: ")
    sql = "SELECT name, email, phone, address FROM contacts WHERE name = %s"
    mycursor.execute(sql, (name,))
    result = mycursor.fetchone()

    if result:
        print(result[0], result[1], result[2], result[3], "\n")
    else:
        print("Contact not found.\n")


def update_contact():
    name = input("Update name: ")

    mycursor.execute("SELECT * FROM contacts WHERE name = %s", (name,))
    result = mycursor.fetchone()

    if result:
        new_email = input("New email: ")
        new_phone = input("New phone: ")
        new_address = input("New address: ")

        sql = "UPDATE contacts SET email = %s, phone = %s, address = %s WHERE name = %s"
        values = (new_email, new_phone, new_address, name)
        mycursor.execute(sql, values)
        mydb.commit()
        print("Contact updated.\n")
    else:
        print("Contact not found.\n")


def delete_contact():
    name = input("Delete name: ")

    mycursor.execute("SELECT * FROM contacts WHERE name = %s", (name,))
    result = mycursor.fetchone()

    if result:
        mycursor.execute("DELETE FROM contacts WHERE name = %s", (name,))
        mydb.commit()
        print("Contact deleted.\n")
    else:
        print("Contact not found.\n")


while True:
    print("1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit")
    choice = input("Choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice.\n")

mycursor.close()
mydb.close()