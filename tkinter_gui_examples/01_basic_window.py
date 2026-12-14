"""Tkinter Example 01: Basic Window with Labels, Entry, and Button."""

import tkinter as tk


def main() -> None:
    window = tk.Tk()
    window.title("Basic Tkinter GUI")
    window.configure(background="pink")
    window.geometry("400x300")

    label1 = tk.Label(window, text="Hello World", font=("Verdana", 14), bg="orange")
    label1.grid(row=0, column=0, padx=10, pady=10)

    label2 = tk.Label(window, text="Please enter your text", font=("Verdana", 14), bg="pink")
    label2.grid(row=1, column=0, padx=10, pady=5)

    entry = tk.Entry(window, fg="black", bg="white", width=30)
    entry.grid(row=2, column=0, padx=10, pady=5)

    def handle_click() -> None:
        text_input = entry.get()
        print("Entered text:", text_input)

    button = tk.Button(
        window,
        text="Click me",
        font=("Verdana", 14),
        bg="white",
        state=tk.NORMAL,
        command=handle_click,
    )
    button.grid(row=3, column=0, padx=10, pady=10)

    window.mainloop()


if __name__ == "__main__":
    main()
