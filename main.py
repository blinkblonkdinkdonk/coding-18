from tkinter import *

window = Tk()
window.title("Interest Calculator")
window.geometry("300x300")

def calculate_interest():
    principal = float(principal_entry.get())
    rate = float(rate_entry.get())
    time = float(time_entry.get())

    interest = (principal * rate * time) / 100. #had ai help with this
    total = principal + interest

    result_label.config(
        text="Interest: " + str(interest) + "\nTotal Amount: " + str(total)
    )

Label(window, text="Simple Interest Calculator", font=("Arial", 14)).pack(pady=10)

Label(window, text="Loan Amount").pack()
principal_entry = Entry(window)
principal_entry.pack()

Label(window, text="Interest Rate (%)").pack()
rate_entry = Entry(window)
rate_entry.pack()

Label(window, text="Time (Years)").pack()
time_entry = Entry(window)
time_entry.pack()

Button(window, text="Calculate", command=calculate_interest).pack(pady=10)

result_label = Label(window, text="", font=("Arial", 11))
result_label.pack(pady=10)

window.mainloop()
