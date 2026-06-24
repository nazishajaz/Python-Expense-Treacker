# Python Project 2: Expense Tracker
# Name: Nazish Ajaz

print("=" * 40)
print("        EXPENSE TRACKER")
print("=" * 40)

total = 0
count = 0
highest = 0
lowest = None

while True:
    expense = input("\nEnter expense amount (or 'q' to quit): ")

    if expense.lower() == "q":
        break

    try:
        expense = float(expense)

        total += expense
        count += 1

        if expense > highest:
            highest = expense

        if lowest is None or expense < lowest:
            lowest = expense

        print(f"✓ Expense Added: {expense}")
        print(f"✓ Running Total: {total}")

    except ValueError:
        print("✗ Invalid input! Please enter a valid number.")

print("\n" + "=" * 40)
print("          EXPENSE SUMMARY")
print("=" * 40)

if count > 0:
    average = total / count

    print(f"Total Expenses : {count}")
    print(f"Total Spent    : {total}")
    print(f"Highest Expense: {highest}")
    print(f"Lowest Expense : {lowest}")
    print(f"Average Expense: {average:.2f}")
else:
    print("No expenses were entered.")

print("=" * 40)
print("Thank you for using Expense Tracker!")