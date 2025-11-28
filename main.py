import tkinter as tk
from tkinter import font

class Calculator:
    # --- Pastel Color Palette ---
    COLOR_BG = "white"
    COLOR_DISPLAY = "#F0F0F0" # Light Grey
    COLOR_NUM_BTN = "#C1FFC1" # Light Mint Green
    COLOR_NUM_BTN_ACTIVE = "#ADFFAD" # Slightly darker mint
    COLOR_OP_BTN = "#FFDAB9" # Peach
    COLOR_OP_BTN_ACTIVE = "#FFE4C4" # Slightly darker peach
    COLOR_CLR_BTN = "#FFB6C1" # Light Pink
    COLOR_CLR_BTN_ACTIVE = "#FFC0CB" # Slightly darker pink
    COLOR_EQ_BTN = "#87CEFA" # Light Sky Blue
    COLOR_EQ_BTN_ACTIVE = "#ADD8E6" # Slightly darker sky blue
    COLOR_TEXT_DARK = "#333333"
    COLOR_TEXT_LIGHT = "white"

    def __init__(self, master):
        self.master = master
        master.title("gemini mathematics")
        master.configure(bg=self.COLOR_BG)

        master.minsize(300, 450)

        # --- State Variables ---
        self.total = 0
        self.current = ""
        self.input_value = True
        self.check_sum = False
        self.op = ""
        self.result = False
        
        # --- Grid Configuration ---
        # Row 0 is for the display, weight 0 to not resize vertically
        master.rowconfigure(0, weight=0) 
        # Rows 1-5 are for buttons, weight 1 to share the space
        for i in range(1, 6):
            master.rowconfigure(i, weight=1)
        for i in range(4):
            master.columnconfigure(i, weight=1)

        # --- Fonts ---
        self.display_font = font.Font(family='Comic Sans MS', size=30, weight='bold')
        self.button_font = font.Font(family='Comic Sans MS', size=16, weight='bold')

        # --- Display ---
        self.display = tk.Entry(master, font=self.display_font, justify='right', bd=0, 
                                bg=self.COLOR_DISPLAY, relief='flat', highlightthickness=0)
        self.display.grid(row=0, column=0, columnspan=4, pady=20, padx=10, sticky="nsew")
        self.display.insert(0, "0")

        # --- Button Layout ---
        button_map = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '.', '+'
        ]
        
        row, col = 1, 0
        for char in button_map:
            self.create_button(char, row, col)
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        self.create_button('=', 5, 0, 4) # Equal button on its own row

    def create_button(self, char, row, col, columnspan=1):
        btn_bg = self.COLOR_NUM_BTN
        btn_active_bg = self.COLOR_NUM_BTN_ACTIVE
        btn_fg = self.COLOR_TEXT_DARK

        if char in ['/', '*', '-', '+']:
            btn_bg = self.COLOR_OP_BTN
            btn_active_bg = self.COLOR_OP_BTN_ACTIVE
            btn_fg = self.COLOR_TEXT_LIGHT
        elif char == 'C':
            btn_bg = self.COLOR_CLR_BTN
            btn_active_bg = self.COLOR_CLR_BTN_ACTIVE
            btn_fg = self.COLOR_TEXT_LIGHT
        elif char == '=':
            btn_bg = self.COLOR_EQ_BTN
            btn_active_bg = self.COLOR_EQ_BTN_ACTIVE
            btn_fg = self.COLOR_TEXT_LIGHT

        btn = tk.Button(self.master, text=char,
                        font=self.button_font, fg=btn_fg,
                        bg=btn_bg, activebackground=btn_active_bg,
                        bd=3, relief='raised', # Standard Tkinter 3D effect
                        command=lambda c=char: self.click_handler(c))
        
        btn.grid(row=row, column=col, columnspan=columnspan, sticky="nsew", padx=2, pady=2)

    # --- Calculator Logic ---
    def click_handler(self, char):
        if char == '=': self.calculate()
        elif char == 'C': self.clear_all()
        elif char in ['/', '*', '-', '+']: self.operation(char)
        elif char == '.': self.decimal()
        else: self.number_press(char)

    def number_press(self, num):
        self.result = False
        temp = self.display.get()
        if self.input_value:
            self.current = num
            self.input_value = False
        else:
            self.current = temp + num if temp != "0" else num
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current)

    def operation(self, op):
        if self.input_value and self.op:
            self.op = op; return
        try:
            if not self.check_sum:
                self.total = float(self.display.get())
            else: self.calculate()
            self.input_value = True
            self.check_sum = True
            self.op = op
            self.result = False
        except ValueError:
            self.display.delete(0, tk.END); self.display.insert(0, "Error")

    def calculate(self):
        if not self.check_sum or not self.op: return
        try:
            val = float(self.display.get())
            if self.op == '+': self.total += val
            elif self.op == '-': self.total -= val
            elif self.op == '*': self.total *= val
            elif self.op == '/': self.total = self.total / val if val != 0 else "Error"

            if self.total == "Error":
                self.display.delete(0, tk.END); self.display.insert(0, "Error")
            else:
                self.display.delete(0, tk.END)
                if isinstance(self.total, float) and self.total.is_integer():
                    self.display.insert(0, str(int(self.total)))
                else:
                    self.display.insert(0, f"{self.total:.8g}".rstrip('0').rstrip('.'))
            
            self.input_value = True
            self.check_sum = False
            self.result = True
            self.op = ""
        except ValueError:
            self.display.delete(0, tk.END); self.display.insert(0, "Error")

    def clear_all(self):
        self.result, self.input_value = False, True
        self.current, self.total, self.op = "0", 0, ""
        self.check_sum = False
        self.display.delete(0, tk.END); self.display.insert(0, "0")

    def decimal(self):
        temp = self.display.get()
        if '.' in temp: return
        self.current = temp + '.' if not self.input_value else '0.'
        self.input_value = False
        self.display.delete(0, tk.END); self.display.insert(0, self.current)

def main():
    root = tk.Tk()
    Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()