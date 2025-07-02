
import matplotlib.pyplot as plt

def get_principal():
    while True:
        try:
            principal = float(input("Enter principal amount (1 - 1,000,000): "))
            if 1 <= principal <= 1_000_000:
                return principal
            else:
                print("Principal must be between $1 and $1,000,000.")
        except ValueError:
            print("Please enter a valid number (e.g., 1000.50).")

def get_interest_rate():
    while True:
        try:
            rate = float(input("Enter interest rate (%) between 1 and 10: "))
            if 1 <= rate <= 10:
                return rate / 100  # convert percent to decimal
            else:
                print("Rate must be between 1% and 10%.")
        except ValueError:
            print("Please enter a valid number (e.g., 5.5).")

def get_years():
    while True:
        try:
            years = int(input("Enter number of years (1-50): "))
            if 1 <= years <= 50:
                return years
            else:
                print("Years must be between 1 and 50.")
        except ValueError:
            print("Please enter a valid integer.")

def generate_interest_report(principal, rate, years):
    print(f"\n{'Year':<6}{'Start Amount':<15}{'Interest':<15}{'End Amount':<15}")
    print("-" * 51)

    amounts = []
    current_amount = principal

    for year in range(1, years + 1):
        start_amount = current_amount
        interest = start_amount * rate
        end_amount = start_amount + interest
        amounts.append(end_amount)
        print(f"{year:<6}${start_amount:<14.2f}${interest:<14.2f}${end_amount:<14.2f}")
        current_amount = end_amount

    return amounts

def plot_growth(amounts):
    years = list(range(1, len(amounts) + 1))
    plt.figure(figsize=(10, 6))
    plt.plot(years, amounts, marker='o', color='blue')
    plt.title("Principal Growth Over Time")
    plt.xlabel("Year")
    plt.ylabel("Amount ($)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
