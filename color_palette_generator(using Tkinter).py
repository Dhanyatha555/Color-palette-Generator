import tkinter as tk
import random

def generate_color():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))

def generate_palette():
    for widget in palette_frame.winfo_children():
        widget.destroy()

    for _ in range(5):  # 5 colors in the palette
        color = generate_color()

        swatch = tk.Frame(palette_frame, bg=color, width=100, height=100)
        swatch.pack(side=tk.LEFT, padx=10, pady=10)

        label = tk.Label(swatch, text=color, bg=color, fg="white" if is_dark(color) else "black")
        label.place(relx=0.5, rely=1.05, anchor="s")

        swatch.bind("<Button-1>", lambda e, c=color: copy_to_clipboard(c))
        label.bind("<Button-1>", lambda e, c=color: copy_to_clipboard(c))

def is_dark(hex_color):
    """Simple brightness check to adjust text color"""
    hex_color = hex_color.lstrip('#')
    r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2 ,4))
    brightness = (r*299 + g*587 + b*114) / 1000
    return brightness < 128

def copy_to_clipboard(color):
    root.clipboard_clear()
    root.clipboard_append(color)
    root.update()
    status_label.config(text=f"Copied {color} to clipboard!", fg="green")

# Main window setup
root = tk.Tk()
root.title("Color Palette Generator")
root.geometry("600x300")
root.configure(bg="white")

title = tk.Label(root, text="🎨 Color Palette Generator", font=("Arial", 16, "bold"), bg="white")
title.pack(pady=10)

generate_button = tk.Button(root, text="Generate New Palette", command=generate_palette, font=("Arial", 12), bg="#4CAF50", fg="white", padx=10, pady=5)
generate_button.pack()

palette_frame = tk.Frame(root, bg="white")
palette_frame.pack(pady=10)

status_label = tk.Label(root, text="", font=("Arial", 10), bg="white")
status_label.pack()

# Initial palette
generate_palette()

root.mainloop()
