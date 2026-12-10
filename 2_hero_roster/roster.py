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
def heroes_by_level(db_path):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    cursor.execute("SELECT name, role, level FROM heroes ORDER BY level DESC, name ASC")
    
    # Fetch all results
    # Use fetch and NOT fetchall to get ALL the results of the query.
    results = cursor.fetchall()
    
    # Close the connection
    connection.close()
    
    return results

def heroes_in_role(db_path, role):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    
    # SKILL 2.3 - select rows with WHERE and with ORDER BY.
    cursor.execute("SELECT name, level FROM heroes WHERE role = (?) ORDER BY name ASC", (role,))
    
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
    cursor.execute("SELECT AVG(level) FROM heroes")

    
    result = cursor.fetchone()

    # Close the connection
    connection.close()

    # SKILL 2.8 - "or 0" prevents the program from returning None, 
    # which would cause an error caught by test_average_level_empty_table
    # Since assertEqual wouldn't equate None with 0
    return result[0] or 0

def count_by_role(db_path):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    # SKILL 2.4.2 - summarize rows with GROUP BY
    cursor.execute("SELECT role, COUNT(role) FROM heroes GROUP BY role")

    # Fetch all results
    results = cursor.fetchall()

    output = {}
    for result in results:
        output[result[0]] = result[1]
    return output

def level_up(db_path, name):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    # SKILL 2.5 - update rows with WHERE
    # If WHERE was left out, 
    # the change would change every column of every row in the table, 
    # including rows that weren't supposed to be changed
    cursor.execute("UPDATE heroes SET level = level + 1 WHERE name = (?)", (name,))

    # Commit the changes 
    # and close the connection
    connection.commit()
    connection.close()

def retire(db_path, name):
    # Connect to the SQLite database 
    # and create a cursor to execute SQL commands
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    # SKILL 2.6 - update rows with WHERE
    # Using f-string could allow dangerous SQL injection
    # ? allows for the database to conduct data handling on its own terms
    # as well as allowing use of quotes in strings
    cursor.execute("DELETE FROM heroes WHERE name = (?)", (name,))

    # Commit the changes 
    # and close the connection
    connection.commit()
    connection.close()

def main(db_path = "guild.db"):
    create_table(db_path)
    
    # Adds heroes
    add_hero(db_path, "Brenna", "Warrior", 3)
    add_hero(db_path, "Corwin", "Mage", 5)
    add_hero(db_path, "Dax", "Rogue", 2)
    add_hero(db_path, "Elsbeth", "Mage", 4)

    # Print by Level
    hero_list = heroes_by_level(db_path)
    print("By level:")
    for hero in hero_list:
        print(f"  {hero[0]} the {hero[1]}, level {hero[2]}")

    # Mages
    print(f"Mages: {heroes_in_role(db_path, "Mage")}")

    # Averages
    print(f"Average level: {average_level(db_path)}")

    # heroes per role
    print(f"Heroes per role: {count_by_role(db_path)}")

    # Actions
    level_up(db_path, "Dax")
    retire(db_path, "Brenna")
    print("After a level-up and a retirement:")

    hero_list = heroes_by_level(db_path)
    for hero in hero_list:
        print(f"  {hero[0]} the {hero[1]}, level {hero[2]}")

if __name__ == "__main__":
    main()