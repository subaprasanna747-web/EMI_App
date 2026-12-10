import numpy as np
from mpl_toolkits.mplot3d import Axes3D
import tkinter as tk
from tkinter import ttk, messagebox
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg




# Global variables (shared across tabs)
loan_amount = 0
annual_rate = 0
years = 0
emi = 0
total_payment = 0
total_interest = 0


def calculate_emi():
    global emi, loan_amount, annual_rate, years, total_interest

    try:
        loan_amount = float(loan_entry.get())
        annual_rate = float(rate_entry.get())
        years = int(year_entry.get())

        # Input validation
        if loan_amount <= 0 or annual_rate <= 0 or years <= 0:
            messagebox.showerror("Invalid Input", "All values must be greater than zero.")
            return

        R = annual_rate / (12 * 100)
        N = years * 12

        emi = loan_amount * R * (1 + R)**N / ((1 + R)**N - 1)

        total_payment = emi * N
        total_interest = total_payment - loan_amount
                # Clear old table data
        for row in tree.get_children():
            tree.delete(row)

        balance = loan_amount
        for month in range(1, N + 1):
            interest = balance * R
            principal = emi - interest
            balance -= principal

            if balance < 0:
                balance = 0

            tree.insert("", "end", values=(
                month,
                round(emi, 2),
                round(principal, 2),
                round(interest, 2),
                round(balance, 2)
            ))


        result_label.config(text=f"Monthly EMI: ₹ {round(emi, 2)}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# Create Main Window
root = tk.Tk()
root.title("Smart Loan Financial Analyzer Pro")
root.geometry("900x600")
root.configure(bg="#1e1e2f")

# Title
title = tk.Label(
    root,
    text="SMART LOAN FINANCIAL ANALYZER PRO",
    font=("Arial", 20, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=10)

# Notebook (Tabs)
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=20)

# -----------------------
# TAB 1 – EMI Calculator
# -----------------------
tab1 = tk.Frame(notebook, bg="#2b2b3c")
notebook.add(tab1, text="EMI Calculator")

tk.Label(tab1, text="Loan Amount (₹)", bg="#2b2b3c", fg="white").pack(pady=10)
loan_entry = tk.Entry(tab1, width=30)
loan_entry.pack()

tk.Label(tab1, text="Annual Interest Rate (%)", bg="#2b2b3c", fg="white").pack(pady=10)
rate_entry = tk.Entry(tab1, width=30)
rate_entry.pack()

tk.Label(tab1, text="Loan Duration (Years)", bg="#2b2b3c", fg="white").pack(pady=10)
year_entry = tk.Entry(tab1, width=30)
year_entry.pack()

tk.Button(
    tab1,
    text="Calculate EMI",
    command=calculate_emi,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=20)
def reset_fields():
    loan_entry.delete(0, tk.END)
    rate_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    result_label.config(text="")

tk.Button(
    tab1,
    text="Reset",
    command=reset_fields,
    bg="#f44336",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=10)


result_label = tk.Label(tab1, text="", bg="#2b2b3c", fg="#00ffcc", font=("Arial", 12))
result_label.pack(pady=20)


# -----------------------
# TAB 2 – Amortization
# -----------------------
tab2 = tk.Frame(notebook, bg="#2b2b3c")
notebook.add(tab2, text="Amortization Table")

columns = ("Month", "EMI", "Principal", "Interest", "Balance")

tree = ttk.Treeview(tab2, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=120)

scrollbar = ttk.Scrollbar(tab2, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# -----------------------
# TAB 3 – Graph Dashboard
# -----------------------
tab3 = tk.Frame(notebook, bg="#2b2b3c")
notebook.add(tab3, text="Graph Dashboard")


def show_graphs():
    if emi == 0:
        messagebox.showwarning("Warning", "Please calculate EMI first")
        return

    for widget in tab3.winfo_children():
        widget.destroy()

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # Pie Chart
    axes[0].pie(
        [loan_amount, total_interest],
        labels=["Principal", "Interest"],
        autopct="%1.1f%%"
    )
    axes[0].set_title("Loan Distribution")

    # Balance Decline Graph
    balances = []
    balance = loan_amount
    R = annual_rate / (12 * 100)
    N = years * 12

    for _ in range(N):
        interest = balance * R
        principal = emi - interest
        balance -= principal
        balances.append(balance if balance > 0 else 0)

    axes[1].plot(balances)
    axes[1].set_title("Loan Balance Over Time")
    axes[1].set_xlabel("Months")
    axes[1].set_ylabel("Remaining Balance")

    canvas = FigureCanvasTkAgg(fig, master=tab3)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)
    def show_3d_surface():
     if loan_amount <= 0:
        messagebox.showwarning("Warning", "Please calculate EMI first")
        return

    for widget in tab4.winfo_children():
        widget.destroy()

    # Create range of interest rates and years
    rates = np.linspace(5, 15, 20)        # 5% to 15%
    years_range = np.linspace(1, 10, 20)  # 1 to 10 years

    R, Y = np.meshgrid(rates, years_range)

    # Convert annual rate to monthly
    monthly_R = R / (12 * 100)
    N = Y * 12

    # EMI formula
    EMI = loan_amount * monthly_R * (1 + monthly_R)**N / ((1 + monthly_R)**N - 1)

    # Create figure
    fig = plt.figure(figsize=(8,6))
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(R, Y, EMI, cmap='viridis')

    ax.set_xlabel("Interest Rate (%)")
    ax.set_ylabel("Loan Tenure (Years)")
    ax.set_zlabel("EMI Amount")
    ax.set_title("3D EMI Surface Analysis")

    canvas = FigureCanvasTkAgg(fig, master=tab4)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)


tk.Button(
    tab3,
    text="Show Analytics",
    command=show_graphs,
    bg="#2196F3",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=20)
# TAB 4 – 3D Surface Graph
tab4 = tk.Frame(notebook, bg="#2b2b3c")
notebook.add(tab4, text="3D Surface Analysis")

# -----------------------
# 3D SURFACE FUNCTION
# -----------------------
def show_3d_surface():
    if loan_amount <= 0:
        messagebox.showwarning("Warning", "Please calculate EMI first")
        return

    for widget in tab4.winfo_children():
        widget.destroy()

    rates = np.linspace(5, 15, 20)
    years_range = np.linspace(1, 10, 20)

    R, Y = np.meshgrid(rates, years_range)

    monthly_R = R / (12 * 100)
    N = Y * 12

    EMI = loan_amount * monthly_R * (1 + monthly_R)**N / ((1 + monthly_R)**N - 1)

    fig = plt.figure(figsize=(8,6))
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(R, Y, EMI, cmap='viridis')

    ax.set_xlabel("Interest Rate (%)")
    ax.set_ylabel("Loan Tenure (Years)")
    ax.set_zlabel("EMI Amount")
    ax.set_title("3D EMI Surface Analysis")

    canvas = FigureCanvasTkAgg(fig, master=tab4)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

# BUTTON FOR TAB 4
tk.Button(
    tab4,
    text="Generate 3D Surface",
    command=show_3d_surface,
    bg="#9C27B0",
    fg="white"
).pack(pady=20)

root.mainloop()




