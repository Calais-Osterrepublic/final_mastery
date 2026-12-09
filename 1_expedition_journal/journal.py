def add_entry(path, place, gold):
    # SKILL 1.1
    # "a" is designed to either add data to an existing file 
    # or add a new file to add data there.
    # "w" is for when you want to overwrite, "a" is if you want to "append" 
    with open(path, "a") as file:
        file.write(f"{place},{gold}\n")

def read_entries(path):
    lines = []
    try:
        with open(path, "r") as file:
            for line in file:
                lines.append(line)
    # SKILL 1.3
    except FileNotFoundError:
        print("The journal is empty.")
        return []
    # SKILL 1.4
    else: # Runs if no exception
        line_output = []
        for line in lines:
            # SKILL 1.2
            output = list((line.strip()).split(","))
            
            # Comment this line out to demonstrate SKILL 1.6
            output[1] = int(output[1])
            
            line_output.append(tuple(output))
        return line_output

def total_gold(path):
    lines = read_entries(path)
    output = 0
    if len(lines) == 0:
        return 0
    else:
        for line in lines:
            output += line[1]
        return output

def main():
    path = "journal.txt"
    while True:
        print("1) Add entry 2) View entries 3) Quit")
        choice = input("Choice: ")
        if choice == "1":
            place = input("Place: ")
            gold = input("Gold found: ")
            if (not gold.isdigit()):
                print("Gold must be a whole number.")
            else:
                gold = int(gold)
                add_entry(path, place, gold)
                print(f"Recorded {gold} gold from {place}.")
        elif choice == "2":
            if(read_entries(path)):
                for index, entry in enumerate(read_entries(path)):
                    print(f"{index + 1}. {entry[0]}: {entry[1]} gold")
                print(f"Total: {total_gold(path)} gold")
            else:
                print("Total: 0 gold")
        elif choice == "3":
            print("Journal closed.")
            break
        else:
            print("Choose 1, 2, or 3.")

if __name__ == "__main__":
    main()