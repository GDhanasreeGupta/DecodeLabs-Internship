# Expense Tracker Program

print("=================================")
print("      EXPENSE TRACKER")
print("=================================")

# Initialize total expense
total_spent = 0

# Ask the user how many expenses they want to enter
num_expenses = int(input("Enter the number of expenses: "))

# Loop to collect expenses
for i in range(1, num_expenses + 1):
    expense = float(input(f"Enter expense {i}: ₹"))
    total_spent += expense

# Display the result
print("\n=================================")
print("         EXPENSE SUMMARY")
print("=================================")
print(f"Total Spent: ₹{total_spent}")
print("=================================")
print("Thank you for using Expense Tracker!")