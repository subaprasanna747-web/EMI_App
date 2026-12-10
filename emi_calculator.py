import matplotlib.pyplot as plt

def calculate_emi(P, annual_rate, years):
    R = annual_rate / (12 * 100)
    N = years * 12

    EMI = (P * R * (1 + R)**N) / ((1 + R)**N - 1)

    total_payment = EMI * N
    total_interest = total_payment - P

    return EMI, total_payment, total_interest


# Taking input from user
P = float(input("Enter Loan Amount: "))
annual_rate = float(input("Enter Annual Interest Rate (%): "))
years = int(input("Enter Loan Duration (in years): "))

emi, total_payment, total_interest = calculate_emi(P, annual_rate, years)

print("\n========== EMI DETAILS ==========")
print("Monthly EMI:", round(emi, 2))
print("Total Payment:", round(total_payment, 2))
print("Total Interest:", round(total_interest, 2))

# Graph Section
months = years * 12
balance = P
balances = []
R = annual_rate / (12 * 100)

for i in range(months):
    interest = balance * R
    principal = emi - interest
    balance -= principal
    balances.append(balance if balance > 0 else 0)

plt.plot(range(months), balances)
plt.title("Loan Balance Over Time")
plt.xlabel("Months")
plt.ylabel("Remaining Loan Amount")
plt.grid(True)
plt.show()
