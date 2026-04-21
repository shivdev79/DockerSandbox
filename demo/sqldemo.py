import pymysql

# Function to create a connection to the MySQL database
def create_connection():
    try:
        return pymysql.connect(
            host="mysqldb",        # MySQL server host (Docker container name or localhost)
            user="root",           # MySQL username
            password="Park@2023",  # MySQL password
            database="healthcare_management2"  # MySQL database name
        )
    except pymysql.MySQLError as e:
        print(f"❌ Error connecting to MySQL: {e}")
        exit(1)


# Function to create a table if it doesn't exist
def create_table(connection):
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usernames (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) UNIQUE
            )
        """)
    connection.commit()


# Function to insert a name into the database
def insert_name(connection, name):
    try:
        with connection.cursor() as cursor:
            cursor.execute("INSERT INTO usernames (name) VALUES (%s)", (name,))
        connection.commit()

        # Also save to file for backup
        with open("servers.txt", "a") as file:
            file.write(name + "\n")

        print(f"✅ Name '{name}' added successfully.")
    except pymysql.IntegrityError:
        print(f"⚠️ Name '{name}' already exists. Skipping duplicate.")


# Function to fetch all usernames
def fetch_all_usernames(connection):
    with connection.cursor() as cursor:
        cursor.execute("SELECT name FROM usernames")
        usernames = [row[0] for row in cursor.fetchall()]
    return usernames


# Main program
def main():
    connection = create_connection()
    create_table(connection)

    while True:
        print("\n--- MENU ---")
        print("1. Add a name")
        print("2. Show all usernames")
        print("3. Quit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter a name: ").strip()
            if name:
                insert_name(connection, name)
            else:
                print("⚠️ Empty name not allowed.")
        elif choice == "2":
            usernames = fetch_all_usernames(connection)
            if usernames:
                print("\n--- Usernames in Database ---")
                for idx, name in enumerate(usernames, start=1):
                    print(f"{idx}. {name}")
            else:
                print("ℹ️ No usernames found in the database.")
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

    connection.close()


if __name__ == "__main__":
    main()
