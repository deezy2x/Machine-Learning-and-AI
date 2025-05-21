print("paycheck calculator\n" + "program calculates net pay based upon hours worked, hourly rate, and taxes paid.")
print("Program Requirements:\n" +
      "Developer:Dorien Fertil\n" +
      "1. Must use float data type for user input.\n"+
      "2. Must round  calculations to two decimal places \n"+
      "3. Must format currency with dollar sign, and to two decimal places.\n")
print("\n User Input")
hours= float(input("hours worked: "))
hourly_rate = float(input("hourly Rate:"))
tax_rate = float(input("Tax Rate(percent):"))

#process
gross_pay = hours * hourly_rate
tax_amount = gross_pay * (tax_rate/100)
net_pay = gross_pay - tax_amount

#output
print("\nProgram Output")
print("Gross pay:\t" , "${0:,.2f}".format(gross_pay))
print("Tax Rate:\t" , "${0:,.2f}".format(tax_rate/100))
print("Tax amount:\t" , "${0:,.2f}".format(tax_amount))
print("Net Pay:\t" , "${0:,.2f}".format(net_pay))