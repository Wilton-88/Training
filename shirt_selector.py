# Simple interactive T-shirt designer using Tkinter
import tkinter as tk
from tkinter import ttk

# Options for the t-shirt
COLORS = ["White", "Black", "Red", "Blue", "Green"]
COLLARS = ["Round", "V-neck", "Polo"]
SLEEVES = ["Short", "Long", "Sleeveless"]
SIZES = ["S", "M", "L", "XL"]

def update_preview(*args):
	color = color_var.get()
	collar = collar_var.get()
	sleeve = sleeve_var.get()
	size = size_var.get()
	# Update preview label
	preview_text = f"T-shirt Preview:\nColor: {color}\nCollar: {collar}\nSleeves: {sleeve}\nSize: {size}"
	preview_label.config(text=preview_text)
	# Change canvas color
	canvas.delete("all")
	color_map = {"White": "#fff", "Black": "#222", "Red": "#e74c3c", "Blue": "#3498db", "Green": "#27ae60"}
	canvas.create_rectangle(20, 20, 180, 120, fill=color_map.get(color, "#fff"), outline="#888", width=2)
	# Draw collar
	if collar == "Round":
		canvas.create_oval(70, 20, 130, 50, fill="#fff", outline="#888")
	elif collar == "V-neck":
		canvas.create_polygon(80, 20, 120, 20, 100, 50, fill="#fff", outline="#888")
	elif collar == "Polo":
		canvas.create_rectangle(85, 20, 115, 40, fill="#fff", outline="#888")
		canvas.create_line(100, 40, 100, 50, fill="#888", width=2)
	# Draw sleeves
	if sleeve == "Short":
		canvas.create_rectangle(10, 40, 40, 80, fill=color_map.get(color, "#fff"), outline="#888")
		canvas.create_rectangle(160, 40, 190, 80, fill=color_map.get(color, "#fff"), outline="#888")
	elif sleeve == "Long":
		canvas.create_rectangle(0, 40, 40, 120, fill=color_map.get(color, "#fff"), outline="#888")
		canvas.create_rectangle(160, 40, 200, 120, fill=color_map.get(color, "#fff"), outline="#888")
	elif sleeve == "Sleeveless":
		pass  # No sleeves

root = tk.Tk()
root.title("T-shirt Designer")
root.geometry("400x400")

mainframe = ttk.Frame(root, padding=20)
mainframe.pack(fill=tk.BOTH, expand=True)

# Option selectors
color_var = tk.StringVar(value=COLORS[0])
collar_var = tk.StringVar(value=COLLARS[0])
sleeve_var = tk.StringVar(value=SLEEVES[0])
size_var = tk.StringVar(value=SIZES[0])

ttk.Label(mainframe, text="Choose T-shirt Options", font=("Arial", 14, "bold")).pack(pady=(0, 10))

options_frame = ttk.Frame(mainframe)
options_frame.pack(pady=5)

ttk.Label(options_frame, text="Color:").grid(row=0, column=0, sticky="e")
ttk.OptionMenu(options_frame, color_var, COLORS[0], *COLORS, command=update_preview).grid(row=0, column=1)
ttk.Label(options_frame, text="Collar:").grid(row=1, column=0, sticky="e")
ttk.OptionMenu(options_frame, collar_var, COLLARS[0], *COLLARS, command=update_preview).grid(row=1, column=1)
ttk.Label(options_frame, text="Sleeves:").grid(row=2, column=0, sticky="e")
ttk.OptionMenu(options_frame, sleeve_var, SLEEVES[0], *SLEEVES, command=update_preview).grid(row=2, column=1)
ttk.Label(options_frame, text="Size:").grid(row=3, column=0, sticky="e")
ttk.OptionMenu(options_frame, size_var, SIZES[0], *SIZES, command=update_preview).grid(row=3, column=1)

# Preview area
preview_label = ttk.Label(mainframe, text="", font=("Arial", 11))
preview_label.pack(pady=10)

canvas = tk.Canvas(mainframe, width=200, height=140, bg="#f4f4f4", highlightthickness=0)
canvas.pack(pady=5)

# Initialize preview
update_preview()

root.mainloop()
