"""Funcal v1.0.0"""
import tkinter as tk
from tkinter import ttk
from tkinter import simpledialog
import funcal
import os
import sys

class Funcal(tk.Tk):
    """Window of Funcal."""

    #---defblock---#

    def __init__(self, screenName = None, baseName = None, className = "Tk", useTk = True, sync = False, use = None):
        super().__init__(screenName, baseName, className, useTk, sync, use)

        self.issue = []; self.precision = 7; self.form = False

        #---GUI porperty---#

        self.title("High-precision Calculator of Junior Function in Complex Number Region v1.0.0")

        width = 630; height = 540 
        x = (self.winfo_screenwidth() - width) // 2; y = (self.winfo_screenheight() - height) // 2
        self.geometry(f"{width}x{height}+{x}+{y}")

        self.resizable(height = False, width = False)

        self.configure(bg = "#9370DB")

        logo = os.path.join(getattr( sys, "_MEIPASS", os.path.dirname( os.path.abspath(__file__) ) ), "logo.ico")
        self.iconbitmap(logo)

        #---Screen porperty---#
        self.put = []

        self.pointer = ["¦"]; self.init = "0¦"

        self.display = tk.StringVar(value = self.init)

        self.show = tk.Frame(self, bg = "#9370DB")
        # Frame for screen and row buttons.
        self.index = len(self.put)
        # Index of pointer.
        self.left = tk.Button(
                              self.show,
                              text = "<-",
                              command = lambda: self.pointermove(True),
                              font = ("Consolas", 16),
                              bg = "#261C63",
                              fg = "#F44747",
                              activebackground = "#261C63",
                              borderwidth = 1
                              ).pack(side = "left", padx = 4, pady = 0, ipady = 20)

        self.right = tk.Button(
                              self.show,
                              text = "->",
                              command = lambda: self.pointermove(False),
                              font = ("Consolas", 16),
                              bg = "#261C63",
                              fg = "#F44747",
                              activebackground = "#261C63",
                              borderwidth = 1
                              ).pack(side = "right", padx = 4, pady = 0, ipady = 20)
        self.show.pack(fill = "x", padx = 10, pady = 0)

        self.screen = tk.Entry(
                          self.show,
                          textvariable = self.display,
                          font = ("Consolas", 36),
                          justify = "right",
                          state = "readonly",
                          readonlybackground = "#191970",
                          fg = "#FFC0CB",
                          relief = "sunken",
                          borderwidth = 3,
                          insertwidth = 0,
                          highlightthickness = 1
                          )
        self.screen.pack(fill = "x", padx = 4, pady = 0, ipady = 20)

        self.screen.bind( "<MouseWheel>", lambda e: self.screen.xview_scroll(-1 if e.delta >0 else 1, "units") )

        self.display.trace_add("write", self.follow)

        #---Frame porperty---#

        self.frame = tk.Frame(self, bg = "#FFB6C1")

        self.frame.pack(fill = "both", expand = True, padx = 10, pady = 10)

        #---Button property---#

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.ROWS = (
                     ("P", "x/y", "x.y", "()", "||", "Del", "C"),
                     ("ln", "lg", "log", "!", "!!", "%", "+"),
                     ("sin", "cos", "tan", "e", "π", "i", "-"),
                     ("sec", "csc", "cot", "7", "8", "9", "×"),
                     ("arcsin", "arccos", "arctan", "4", "5", "6", "÷"),
                     ("sh", "ch", "th", "1", "2", "3", "^"),
                     ("arsh", "arch", "arth", "°", "0", ".", "=")
                     )

        self.function_tuple = (
                               "ln", "lg", "log", "sin", "cos", "tan", "sec", "csc", "cot", 
                               "arcsin", "arccos", "arctan", "sh", "ch", "th", "arsh", "arch", "arth"
                               )
        self.insert = {
                       "P": self.adjust, "()": self.bracket, "||": self.absolute,
                       "x/y": self.fraction, "x.y": self.decimal,
                       "Del": self.delete, "C": self.clear, "=": self.equal
                       }

        self.keys = {}
        for r, row in enumerate(self.ROWS):
        # Creat the buttons in the frame.
            self.frame.rowconfigure(r, weight = 1) 
            for c, button in enumerate(row):
            # Creat buttons.
                if button in self.insert:
                    command = self.insert[button]
                # Call the insert method.
                else:
                    command = lambda t = button: self.push(t)
                # Push the text to screen.
                fg = self.buttoncolor(r, c)
                btn = tk.Button(
                                self.frame,
                                text = button,
                                command = command,
                                bg = "#261C63",
                                fg = fg,
                                font = ("Consolas", 14),
                                borderwidth = 1
                                )
                btn.grid(row = r, column = c, sticky = "nsew", padx = 2, pady = 2)
                self.keys[button] = btn

        for c in range(7):
            self.frame.columnconfigure(c, weight = 1)

        #---File property---#
        
        if getattr(sys, "frozen", False):
            ROOT = os.path.expanduser("~")
        else:
            ROOT = os.path.dirname(__file__)
        self.HISTORY = os.path.join(ROOT, "funcal_history.txt")

        #--- ---#

        self.start()
        #Welcome!

    #---defblock---#

    def start(self) -> None:
        """Show the roles of funcal when user open it."""
        HELP = """
               Welcome to use Funcal("High-precision 
               Calculator of Junior Function in Complex 
               Number Region v1.0.0")!

               Tab [P] to adjust the precision.

               Tab [x.y] or [x/y] to change the form
               (decimal or fraction) of returned answer

               Tab [%] and [()] and [=] to load the 
               history of calculation.

               Tab [%] and [0] and [=] to clean the 
               history of calculation.

               Notice: [%] means module but not percent.

               Have fun!

               欢迎使用Funcal（复数域上的高精度初等函数计算器）。

               按[P]键调节你想要的精度。

               按[x.y]或[x/y]来改变输出答案的形式（小数或分数）。

               按[%]和[()]和[=]来读取计算的历史记录。

               按[%]和[0]和[=]来清空计算的历史记录。

               注意：[%]表示取模而不是百分比。

               玩的开心！
               """
        Welcome = tk.Toplevel(self)
        Welcome.title("Welcome!")
        Welcome.geometry("630x360")
        text = tk.Text(Welcome, bg = "#9370DB", fg = "#FFC0CB", font = ("Consolas", 12), state = "normal")
        text.pack(fill = "both", expand = True, padx = 10, pady = 10)
        text.insert("1.0", HELP)
        text.configure(state = "disabled")

    #---defblock---#

    def follow(self, *_: object) -> None:
        """Keep the pointer inside the viewport on overflow."""
        self.screen.xview_moveto( self.index / max( 1, len(self.put) ) + 1 )

    #---defblock---#

    def push(self, ch: str) -> None:
        """Push the character to screen."""
        if not self.put:
            self.display.set(self.init)
        # Initial display
        if self.display.get() == self.init:
        # Replace the initial "0"
            self.display.set(ch + "¦")
            self.put.append(ch)

            if ch != "|":
                self.issue.append(ch)
            # Translate from "||" to "<>" to calculate absolute.
            self.index += 1

            if ch in self.function_tuple:
            # Give the bracket of the function.
                if ch == "log":
                # Distinguish logarithm`s base and argument: tab log -> log(¦~).
                    self.bracket()
                    self.push("~")
                    self.pointermove(True)
                else:
                # Give other function`s bracket: tab fun -> fun(¦).
                    self.bracket()

        else:
            left = self.put[ : self.index]; right = self.put[self.index : ]
            left.append(ch)
            self.put = left + right
            # There`s a interesting(stupid) characteristic in Python:
            # A self-parameter of a self-list`s length dosen`t change when change the self-list in a self-function.
            # So I make the index + 1.
            if ch != "|":
                self.issue.insert(self.index, ch)
            # Translate from "||" to "<>" to calculate absolute.
            self.index += 1

            if ch in self.function_tuple:
            # Give the bracket of the function.
                if ch == "log":
                # Distinguish logarithm`s base and argument: tab log -> log(¦~).
                    self.bracket()
                    self.push("~")
                    self.pointermove(True)
                else:
                # Give other function`s bracket: tab fun -> fun(¦).
                    self.bracket()

            self.display.set( "".join(left + self.pointer + right) )

    #---defblock---#

    def pointermove(self, leftward: bool) -> None:
        """Make the pointer moving."""
        if leftward:
        # Move left
            self.index -= (1 if self.index > 0 else 0)
            left = self.put[ : self.index]; right = self.put[self.index : ]
            self.display.set( "".join(left + self.pointer + right) )
        else:
        # Move right.
            self.index += (1 if self.index < len(self.put) else 0) 
            left = self.put[ : self.index]; right = self.put[self.index : ]
            self.display.set( "".join(left + self.pointer + right) )

    #---defblock---#

    def buttoncolor(self, r: int, c: int) -> str:
        """Set the buttons` color."""
        if (r, c) in ( (0, 0), (0, 1), (0, 5), (0, 6), (6, 6) ):
            return "#F44747"
        elif (r, c) == (0, 2):
            return "#008000"
        # set the adjustment buttons` color.
        elif r in (2, 3, 4, 5, 6) and c in (3, 4, 5):
            return "#B5CEA8"
        # set the number and angle buttons` color.
        else:
            return "#C586C0"
        # set the function buttons` color.

    #---defblock---#

    def adjust(self) -> None:
        """P -> adjust precision."""
        p = simpledialog.askinteger(
                                    "Precision",
                                    f"Please input a intgeter to adjust precision",
                                    parent = self,
                                    initialvalue = self.precision,
                                    minvalue = 0
                                    )
        if p is not None:
            self.precision = p

    #---defblock---#

    def bracket(self) -> None:
        """() -> move the pointer in the bracket."""
        self.push("("); self.push(")")
        self.pointermove(True)

    #---defblock---#

    def absolute(self) -> None:
        """|| -> move the pointer in the bracket."""
        self.push("|"); self.issue.insert(self.index - 1, "<")
        self.push("|"); self.issue.insert(self.index - 1, ">")
        self.pointermove(True)

    #---defblock---#

    def fraction(self) -> None:
        """x/y -> give a answer in fraction form."""
        self.form = True
        self.keys["x.y"].configure(fg = "#F44747")
        self.keys["x/y"].configure(fg = "#008000")

    #---defblock---#

    def decimal(self) -> None:
        """x.y -> give a answer in decimal form."""
        self.form = False
        self.keys["x.y"].configure(fg = "#008000")
        self.keys["x/y"].configure(fg = "#F44747")

    #---defblock---#

    def delete(self) -> None:
        """Delete the character in front of the pointer."""
        put_left = self.put[ : self.index]; issue_left = self.issue[ : self.index]
        if put_left and issue_left:
            put_left.pop(); issue_left.pop()
        #Delete the character before pointer
        self.put = put_left + self.put[self.index : ]
        self.issue = issue_left + self.issue[self.index : ]

        self.display.set( "".join( put_left + self.pointer + self.put[self.index : ] ) )
        self.index -= (1 if self.index >0 else 0)

    #---defblock---#

    def clear(self) -> None:
        """Clear the screen."""
        self.display.set(self.init)
        self.put = []; self.issue = []
        self.index = len(self.put)

    #---defblock---#

    def equal(self) -> None:
        """Display the answer and save or check or clean the history."""
        file = self.HISTORY
        question = "".join(self.put); history = ""

        if self.put == ["%", "(", ")"]:
        # Check the history.
            self.clear()
            self.loader()
            return

        if self.put == ["%", "0"]:
        # Clean the history.
            self.clear()
            with open(file, "w") as f:
                pass
            self.display.set("History Cleaned")
            return

        try:
            answer = funcal.cal("".join(self.issue), self.precision, self.form)
            self.display.set(answer)
        except Exception as e:
            self.display.set(type(e).__name__ if type(e) == ZeroDivisionError else "InputError")

        with open(file, "a", encoding = "utf-8") as f:
        # Save the history.
            history += question + "=" + answer + "\n\n"
            f.write(history)

    #---defblock---#

    def loader(self) -> None:
        """To load the history of calculation"""
        history = self.HISTORY

        with open(history, "a"):
            pass
        # Creat a history file if not history.txt
        os.startfile(history)

    #---defblock---#

if __name__ == "__main__":
    Funcal().mainloop()