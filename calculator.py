import tkinter as tk

class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")
        master.configure(bg='yellow')

        self.expression = ""
        self.equation = tk.StringVar()

        # Entry field for expression
        self.expression_field = tk.Entry(master, textvariable=self.equation, font=('arial', 20, 'bold'), bd=10, insertwidth=2, width=14, borderwidth=4)
        self.expression_field.grid(row=0, column=0, columnspan=4)
        self.expression_field.configure(bg="lightgrey")

        # Button layout
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        row_val = 1
        col_val = 0
        for button_text in buttons:
            self.create_button(button_text, row_val, col_val)
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

    def create_button(self, text, row, col):
        if text.isdigit():
            color = 'blue'
        elif text in ['/', '*', '-', '+', '=', 'C']:
            color = 'black'
        else:
            color = 'black'

        button = tk.Button(self.master, text=text, fg=color, bg='white',
                           command=lambda: self.button_click(text),
                           height=2, width=7, font=('arial', 14, 'bold'))
        button.grid(row=row, column=col, padx=5, pady=5)
        self.master.grid_rowconfigure(row, weight=1)
        self.master.grid_columnconfigure(col, weight=1)


    def button_click(self, item):
        if item == 'C':
            self.expression = ""
            self.equation.set("")
        elif item == '=':
            try:
                # 'eval' can be risky with untrusted input, but for a simple calculator it's acceptable.
                result = str(eval(self.expression))
                self.equation.set(result)
                self.expression = result
            except:
                self.equation.set(" error ")
                self.expression = ""
        else:
            self.expression = self.expression + str(item)
            self.equation.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    my_gui = Calculator(root)
    root.mainloop()
