"""Tkinter Example 03: Message Widget, Scales (Sliders), and Scrollable Listbox."""

import tkinter as tk


def main() -> None:
    window = tk.Tk()
    window.title("Advanced Tkinter Widgets Demo")
    window.configure(background="#f0f0f0")
    window.geometry("420x900")

    tk.Label(window, text="Hello World", font=("Verdana", 14), bg="orange").grid(row=0, column=0, pady=5)
    tk.Label(window, text="Please enter your text", font=("Verdana", 14), bg="pink").grid(row=1, column=0, pady=5)

    entry = tk.Entry(window, fg="black", bg="white", width=30)
    entry.grid(row=2, column=0, pady=5)

    tk.Button(
        window,
        text="Click me",
        font=("Verdana", 14),
        bg="white",
        command=lambda: print("Input:", entry.get()),
    ).grid(row=3, column=0, pady=5)

    tk.Label(window, text="Please choose your food", font=("Verdana", 12), bg="white").grid(row=4, column=0, pady=10)
    tk.Checkbutton(window, width=15, text="Burger", font=("Verdana", 12), bg="white").grid(row=5, column=0)
    tk.Checkbutton(window, width=15, text="Pizza", font=("Verdana", 12), bg="white").grid(row=6, column=0)

    radio_var = tk.IntVar(value=0)
    tk.Label(window, text="Choose one option", font=("Verdana", 12), bg="pink").grid(row=7, column=0, pady=10)
    tk.Radiobutton(window, width=15, text="Burger", font=("Verdana", 12), bg="pink", variable=radio_var, value=0).grid(row=8, column=0)
    tk.Radiobutton(window, width=15, text="Pizza", font=("Verdana", 12), bg="pink", variable=radio_var, value=1).grid(row=9, column=0)

    fruit_list = tk.Listbox(window, height=4)
    for idx, item in enumerate(["Apple", "Mango", "Grape", "Any other"], start=1):
        fruit_list.insert(idx, item)
    fruit_list.grid(row=10, column=0, pady=10)

    message_var = tk.Message(window, text="Hello: This is our sample message.", bg="pink", width=250)
    message_var.grid(row=11, column=0, pady=10)

    scale_vertical = tk.Scale(window, from_=0, to=50)
    scale_vertical.grid(row=12, column=0)

    scale_horizontal = tk.Scale(window, from_=0, to=100, orient=tk.HORIZONTAL)
    scale_horizontal.grid(row=13, column=0)

    scrollbar = tk.Scrollbar(window)
    scrollbar.grid(row=14, column=1, sticky="ns")

    scroll_list = tk.Listbox(window, yscrollcommand=scrollbar.set, height=8)
    for line in range(50):
        scroll_list.insert(tk.END, f"Line number {line}")
    scroll_list.grid(row=14, column=0)
    scrollbar.config(command=scroll_list.yview)

    window.mainloop()


if __name__ == "__main__":
    main()
