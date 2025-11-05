#---------- Exercise 1 ----------

def ex01():
    """Asks user for their name and age, greets them and tells them next age they will be"""
    name = input("Enter your name: ")
    age = input("Enter your current age: ")
    age = int(age)
    greeting = (f"Hello, {name}! Next year you will be {age+1}.")
    print(greeting)

if __name__ == "__main__":
    ex01()

#---------- Exercise 2 ----------

def ex02():
    """Asks user for price and quantity, computes subtotal, 6% tax, and total. Displays each, rounded to two decimals"""
    price = input("Input a price of the item purchased: ")
    quantity = input("Input the quantity of the item purchased: ")
    subtotal = float(price) * int(quantity)
    print(f"{subtotal:.2f}")
    tax = (f"The tax is ${(float(price) * int(quantity) * 0.06):.2f}")
    print(tax)
    total = (f"The total after tax is ${(float(price) * int(quantity) * 1.06):.2f}")
    print(total)

if __name__ == "__main__":
    ex02()

#---------- Exercise 3 ----------

def ex03():
    """Inputs a name in an odd way, cleans the name, counts characters and puts name into upper case"""
    name = input("Input a full name (eg.   aLeX JoRdan   ): ")
    cleaned_name = name.strip()
    char_count = len(cleaned_name)
    upper_name = cleaned_name.upper()
    print(f"Cleaned name: {cleaned_name}")
    print(f"Number of characters (no leading/trailing spaces): {char_count}")
    print(f"Name in uppercase: {upper_name}")

if __name__ == "__main__":
    ex03()

#---------- Exercise 4 ----------

def ex04():
    """Asks for a test grade, determines letter grade"""
    score = input("Input a test score (0-100): ")
    score = int(score)
    if 93 <= score <= 100:
        grade = "A"
    elif 86 <= score < 93:
        grade = "B"
    elif 78 <= score < 86:
        grade = "C"
    elif 70 <= score < 78:
        grade = "D"
    elif 0 <= score < 70:
        grade = "F"
    else:
        print("Invalid")
    print(f"The letter grade is: {grade}")

if __name__ == "__main__":
    ex04()

#---------- Exercise 5 ----------

def ex05():
    """Asks the user if they have a ticket and are on time, determines if admitted or denied"""
    ticket = input("Do you have a ticket? (y/n): ")
    arrival = input("Did you arrive on time? (y/n): ")

    if ticket.lower() == 'y' and arrival.lower() == 'y':
        print("Admitted")
    elif arrival.lower() =='n' and ticket.lower() == 'y':
        print("Late check-in")
    else:
        print("Denied")

if __name__ == "__main__":
    ex05()

#---------- Exercise 6 ----------

def ex06():
    """Asks for positive integer until user enters one"""
    positive = input("Enter a positive integer: ")
    while positive:
        if int(positive) > 0:
            print(f"Thanks! You entered {positive}")
            break
        positive = input("That is not a positive integer. Please try again: ")

if __name__ == "__main__":
    ex06()

#---------- Exercise 7 ----------

def ex07():
    """repeatedly asks for item prices until user enters 'q', prints the number of items and average price"""
    price = input("input the price of the item: ")
    count = 0
    total = 0.0
    while price.lower() != 'q':
        total += float(price)
        count += 1
        price = input("input the price of the item: ")
    if count > 0:
        average = total / count
        print(f"You entered {count} items. The average price is ${average:.2f}")
    else:
        print("No data")

if __name__ == "__main__":
    ex07()

#---------- Exercise 8 ----------

def ex08():
    """Asks for a positive integer n (<= 20), prints the squares of 1..n, uses try/except for errors or if something other than a number is entered"""
    n = input("Enter a positive integer (<= 20): ")
    try:
        n = int(n)
        if n <= 0 or n > 20:
            print("Invalid input")
            return 
    except ValueError:
        print("Invalid input, enter an integer <= 20")
        return
    print("Number\tSquare")
    for i in range(1, n + 1):
        print(f"{i}\t{i**2}")

if __name__ == "__main__":
    ex08()

#---------- Exercise 9 ----------

def ex09():
    """uses a loop to have the user enter foods until they type 'q', stores food, trims spaces, prints items and length, can ask whether somthing is in the list"""
    food = input("Input a food: ")
    count = 0
    total = 0.0
    food_list = []
    while food.lower() != 'q':
        cleaned_food = food.strip()
        food_list.append(cleaned_food)
        food = input("Input a food: ")
    print("You entered the following foods:")
    for item in food_list:
        print(item)
    print(f"Total number of foods entered: {len(food_list)}")
    search = input("Would you like to search for food in the list? (y/n): ")
    if search.lower() == 'y':
        food_find = input("Input a food to search for: ").strip()
        if food_find in food_list:
            print(f"{food_find} is in the list.")
        else:
            print(f"{food_find} is not in the list.")

if __name__ == "__main__":
    ex09()

#---------- Exercise 10 ----------

def ex10():
    """uses a dictionary, contains three state abbreviations to capitals"""
    States = {
    "PA": "Harrisburg",
    "TX": "Austin",
    "MT": "Helena"
    }
    state_abbr = input("Enter a state abbreviation (e.g., PA, TX, MT): ").upper()
    if state_abbr in States:
        capital = States[state_abbr]
        print(f"The capital of {state_abbr} is {capital}.")
    else:
        print("Unknown")

if __name__ == "__main__":
    ex10()

#---------- Exercise 11 ----------

def ex11():
    """asks for two integers and prints the quotient, if bad data entered or divides by zero, prints error and re-prompts"""
    while True:
        try:
            num1 = int(input("Enter the numerator (integer): "))
            num2 = int(input("Enter the denominator (integer): "))
            quotient = num1 / num2
        except ValueError:
            print("Error: Enter valid integers.")
            continue
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")
            continue
        else:
            print(f"The quotient of {num1} divided by {num2} is {quotient}.")
            break

if __name__ == "__main__":
    ex11()
