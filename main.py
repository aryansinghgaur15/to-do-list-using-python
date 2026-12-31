
import tkinter as tk
from gui import TodoGUI


def main():

    root = tk.Tk()

    app = TodoGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()

