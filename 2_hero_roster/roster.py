import sqlite3

def create_table(db_path):
    # Connect to the SQLite database (or create it if it doesn't exist)
    connection = sqlite3.connect(db_path)

    # Create a cursor object to execute SQL commands
    cursor = connection.cursor()

    # SKILL 2.1 - create a table with a primary key.
    cursor.execute('''CREATE TABLE IF NOT EXISTS heroes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    role TEXT NOT NULL,
                    level INTEGER NOT NULL
                )''')
    # Commit the changes 
    # and close the connection
    connection.commit()
    connection.close()

def add_hero(db_path, name, role, level):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    #SKILL 2.2 - insert rows with ? placeholders and commit.
    cursor.execute("INSERT INTO heroes (name, role, level) VALUES (?, ?, ?)", (name, role, level))
    
    # Commit the changes 
    # and close the connection
    connection.commit()
    connection.close()

# Selects every hero, highest level first. If two or more heroes have the same level, sort them alphbetically by name
def heros_by_level(db_path):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute("SELECT * FROM heroes ORDER BY level DESC, name ASC")
    
    # Fetch all results
    # Use fetch and NOT fetchall to get ALL the results of the query.
    results = cursor.fetchall()
    
    # Close the connection
    connection.close()
    
    return results

def heros_in_role(db_path, role):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    # SKILL 2.3 - select rows with WHERE and with ORDER BY.
    cursor.execute("SELECT * FROM heroes WHERE role = (?) ORDER BY name ASC", (role))
    
    # Fetch all results
    results = cursor.fetchall()
    
    # Close the connection
    connection.close()
    
    return results


def average_level(db_path):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    # SKILL 2.4.1 - summarize rows with an aggregate (AVG)
    cursor.execute("SELECT AVG(level) FROM heros")

    result = cursor.fetch()

    # Close the connection
    connection.close()

    return result

def count_by_rol(db_path):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    # SKILL 2.4.2 - summarize rows with GROUP BY
    cursor.execute("SELECT role, COUNT(role) FROM heros GROUP BY")

    # Fetch all results
    results = cursor.fetchAll()

    output = {}
    for result in results:
        output.