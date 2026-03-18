def main():
    # Display a welcome message to the user
    print("--- Monthly Coffee Expense Tracker ---")

    try:
        # Ask the user for the number of coffees bought and convert to an integer
        count = int(input("How many coffees did you buy this month? "))
        
        # Ask for the price per coffee and convert to a decimal (float)
        price = float(input("What is the average price per coffee? "))
        
        # Ask for the monthly budget limit
        budget = float(input("What is your monthly coffee budget? "))

        # Calculate the total amount spent
        total = count * price
        print(f"\nTotal spent this month: ${total:.2f}")

        # Check if the total spent is within the budget
        if total <= budget:
            difference = budget - total
            # Tell the user how much they saved
            print(f"Great job! You are under budget by ${difference:.2f}.")
        else:
            difference = total - budget
            # Tell the user how much they went over budget
            print(f"Warning: You are over budget by ${difference:.2f}.")

    except ValueError:
        # Handle cases where the user enters non-numeric text
        print("Error: Please enter valid numbers for count, price, and budget.")

main()