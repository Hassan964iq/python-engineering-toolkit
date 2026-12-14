"""Tkinter Example 02: Checkbuttons, Radiobuttons, and Listbox."""

import tkinter as tk


def main() -> None:
    window = tk.Tk()
    window.title("Selection Widgets Demo")
    window.configure(background="pink")
    window.geometry("450x750")

    tk.Label(window, text="Hello World", font=("Verdana", 14), bg="orange").grid(row=0, column=0, pady=5)
    tk.Label(window, text="Please enter your text", font=("Verdana", 14), bg="pink").grid(row=1, column=0, pady=5)

    entry = tk.Entry(window, fg="black", bg="white", width=30)
    entry.grid(row=2, column=0, pady=5)

    burger_var = tk.BooleanVar()
    pizza_var = tk.BooleanVar()
    radio_var = tk.IntVar(value=0)

    def submit_form() -> None:
        print("Text input:", entry.get())
        print("Checkboxes -> Burger:", burger_var.get(), "| Pizza:", pizza_var.get())
        print("Radio selection:", "Burger" if radio_var.get() == 0 else "Pizza")

    tk.Button(
        window,
        text="Submit",
        font=("Verdana", 14),
        bg="white",
        command=submit_form,
    ).grid(row=3, column=0, pady=10)

    tk.Label(window, text="Select your favorite foods", font=("Verdana", 12), bg="white").grid(row=4, column=0, pady=10)
    tk.Checkbutton(window, width=15, text="Burger", font=("Verdana", 12), bg="white", variable=burger_var).grid(row=5, column=0)
    tk.Checkbutton(window, width=15, text="Pizza", font=("Verdana", 12), bg="white", variable=pizza_var).grid(row=6, column=0)

    tk.Label(window, text="Choose one main meal", font=("Verdana", 12), bg="pink").grid(row=7, column=0, pady=10)
    tk.Radiobutton(window, width=15, text="Burger", font=("Verdana", 12), bg="pink", variable=radio_var, value=0).grid(row=8, column=0)
    tk.Radiobutton(window, width=15, text="Pizza", font=("Verdana", 12), bg="pink", variable=radio_var, value=1).grid(row=9, column=0)

    listbox = tk.Listbox(window)
    for index, fruit in enumerate(["Apple", "Mango", "Grape", "Any other"], start=1):
        listbox.insert(index, fruit)
    listbox.grid(row=10, column=0, pady=20)

    window.mainloop()


if __name__ == "__main__":
    main()
