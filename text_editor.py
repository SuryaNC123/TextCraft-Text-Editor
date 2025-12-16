import tkinter as tk
from tkinter import filedialog, messagebox

# ---------------- FILE FUNCTIONS ----------------
def new_file():
    text.delete("1.0", tk.END)
    update_status()

def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, "r") as file:
            text.delete("1.0", tk.END)
            text.insert(tk.END, file.read())
        update_status()

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get("1.0", tk.END))
        messagebox.showinfo("Info", "File Saved Successfully")

# ---------------- TEXT COLOR FUNCTION ----------------
def change_color(color):
    text.config(fg=color)

# ---------------- FONT SIZE FUNCTIONS ----------------
current_font_size = 12
current_font_family = "Helvetica"

def increase_font():
    global current_font_size
    current_font_size += 2
    text.config(font=(current_font_family, current_font_size))

def decrease_font():
    global current_font_size
    if current_font_size > 6:
        current_font_size -= 2
        text.config(font=(current_font_family, current_font_size))

def reset_font():
    global current_font_size
    current_font_size = 12
    text.config(font=(current_font_family, current_font_size))

# ---------------- STATUS BAR FUNCTION ----------------
def update_status(event=None):
    line, col = text.index("insert").split(".")
    status.config(text=f"Ln {line}, Col {int(col)+1}")

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("TextCraft")
root.geometry("800x600")

menu = tk.Menu(root)
root.config(menu=menu)

# ---------------- FILE MENU ----------------
file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# ---------------- EDIT MENU ----------------
edit_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Edit", menu=edit_menu)

edit_menu.add_command(label="Undo", command=lambda: text.event_generate("<<Undo>>"))
edit_menu.add_command(label="Redo", command=lambda: text.event_generate("<<Redo>>"))
edit_menu.add_separator()
edit_menu.add_command(label="Cut", command=lambda: text.event_generate("<<Cut>>"))
edit_menu.add_command(label="Copy", command=lambda: text.event_generate("<<Copy>>"))
edit_menu.add_command(label="Paste", command=lambda: text.event_generate("<<Paste>>"))

# ---------------- FORMAT MENU ----------------
format_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Format", menu=format_menu)

# Text Color submenu
color_menu = tk.Menu(format_menu, tearoff=0)
format_menu.add_cascade(label="Text Color", menu=color_menu)

color_menu.add_command(label="Black", command=lambda: change_color("black"))
color_menu.add_command(label="Blue", command=lambda: change_color("blue"))
color_menu.add_command(label="Red", command=lambda: change_color("red"))
color_menu.add_command(label="Green", command=lambda: change_color("green"))

# Font Size submenu
font_menu = tk.Menu(format_menu, tearoff=0)
format_menu.add_cascade(label="Font Size", menu=font_menu)

font_menu.add_command(label="Increase", command=increase_font)
font_menu.add_command(label="Decrease", command=decrease_font)
font_menu.add_command(label="Reset", command=reset_font)

# ---------------- TEXT AREA (UNDO ENABLED) ----------------
text = tk.Text(root, wrap=tk.WORD, font=(current_font_family, current_font_size), fg="blue", undo=True)
text.pack(expand=True, fill=tk.BOTH)

# Status bar updates
text.bind("<KeyRelease>", update_status)
text.bind("<ButtonRelease-1>", update_status)

# ---------------- STATUS BAR ----------------
status = tk.Label(root, text="Ln 1, Col 1", anchor="w")
status.pack(side=tk.BOTTOM, fill=tk.X)

update_status()

root.mainloop()
