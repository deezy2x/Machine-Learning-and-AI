def get_requirements():
    print("Payroll Program Requirements")
    print("Calculate pay based on base hours, overtime, and holiday hours.\n")

def calculate_payroll():
    BASE_HOURS = 40
    OT_RATE = 1.5
    HOLIDAY_RATE = 2.0

    print("Input:")
    hours = float(input("Enter hours worked: "))
    holiday_hours = float(input("Enter holiday hours worked: "))
    pay_rate = float(input("Enter hourly pay rate: $"))

    if hours > BASE_HOURS:
        base_hours = BASE_HOURS
        overtime_hours = hours - BASE_HOURS
    else:
        base_hours = hours
        overtime_hours = 0

    base_pay = base_hours * pay_rate
    overtime_pay = overtime_hours * pay_rate * OT_RATE
    holiday_pay = holiday_hours * pay_rate * HOLIDAY_RATE
    gross_pay = base_pay + overtime_pay + holiday_pay

    print_pay(base_pay, overtime_pay, holiday_pay, gross_pay)

def print_pay(base_pay, overtime_pay, holiday_pay, gross_pay):
    print("\nOutput:")
    print("{0:<10} ${1:,.2f}".format('Base:', base_pay))
    print("{0:<10} ${1:,.2f}".format('Overtime:', overtime_pay))
    print("{0:<10} ${1:,.2f}".format('Holiday:', holiday_pay))
    print("{0:<10} ${1:,.2f}".format('Gross:', gross_pay))
