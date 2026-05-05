import tkinter as tk
from tkinter import messagebox

# Function to calculate SI and CI
def calculate_interest():
    try:
        # Get and validate inputs
        principal = float(entry_principal.get())
        time = float(entry_time.get())
        rate = float(entry_rate.get())

        if principal < 0 or time < 0 or rate < 0:
            messagebox.showerror("Invalid Input", "Please enter non-negative values.")
            return
        # Calculate Simple Interest
        simple_interest = (principal * time * rate) / 100
        # Calculate Compound Interest
        compound_interest = principal * (1 + rate / 100) ** time - principal
        # Display results
        label_si_result.config(text=f"Simple Interest: {simple_interest:.2f}")
        label_ci_result.config(text=f"Compound Interest: {compound_interest:.2f}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")
# Create the main window
root = tk.Tk()
root.title("Interest Calculator")
# Create and place widgets
label_principal = tk.Label(root, text="Principal Amount:")
entry_principal = tk.Entry(root)
label_time = tk.Label(root, text="Time (years):")
entry_time = tk.Entry(root)
label_rate = tk.Label(root, text="Rate of Interest (%):")
entry_rate = tk.Entry(root)
button_calculate = tk.Button(root, text="Calculate", command=calculate_interest)
label_si_result = tk.Label(root, text="Simple Interest: ")
label_ci_result = tk.Label(root, text="Compound Interest: ")
label_principal.grid(row=0, column=0, padx=10, pady=10)
entry_principal.grid(row=0, column=1, padx=10, pady=10)
label_time.grid(row=1, column=0, padx=10, pady=10)
entry_time.grid(row=1, column=1, padx=10, pady=10)
label_rate.grid(row=2, column=0, padx=10, pady=10)
entry_rate.grid(row=2, column=1, padx=10, pady=10)
button_calculate.grid(row=3, column=0, columnspan=2, pady=10)
label_si_result.grid(row=4, column=0, columnspan=2, pady=5)
label_ci_result.grid(row=5, column=0, columnspan=2, pady=5)
# Start the main event loop
root.mainloop()
