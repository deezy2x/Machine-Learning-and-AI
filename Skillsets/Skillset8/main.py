 #!/usr/bin/env python3
from functions import get_principal, get_interest_rate, get_years, generate_interest_report, plot_growth
def main():
    principal = get_principal()
    rate = get_interest_rate()
    years = get_years()

    amounts = generate_interest_report(principal, rate, years)
    plot_growth(amounts)

if __name__ == "__main__":
    main()
