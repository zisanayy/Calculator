import customtkinter as ctk
import tkinter as tk
import math

ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("Advanced Calculator with History")
app.geometry("900x550")

colors = ["blue", "green", "red", "orange", "purple"]
modes = ["Dark", "Light"]
selected_color = colors[0]

entry = ctk.CTkEntry(app, width=340, height=50, font=("Arial", 24))
entry.grid(row=0, column=0, columnspan=6, padx=20, pady=20, sticky="w")

history_frame = ctk.CTkFrame(app, width=220, height=400)
history_list = ctk.CTkTextbox(history_frame, width=200, height=360, font=("Arial", 12))
history_list.configure(state="disabled")  
history_scroll = ctk.CTkScrollbar(history_frame, command=history_list.yview)
history_list.configure(yscrollcommand=history_scroll.set)

history_list.grid(row=0, column=0, padx=5, pady=5)
history_scroll.grid(row=0, column=1, sticky="ns")
history_frame.grid_propagate(False)
history_visible = False

def clear_history():
    history_list.configure(state="normal")
    history_list.delete("1.0", "end")
    history_list.configure(state="disabled")


def toggle_history():
    global history_visible
    if history_visible:
        history_frame.grid_remove()
        entry.grid_configure(columnspan=6)
        history_visible = False
    else:
        history_frame.grid(row=1, column=6, rowspan=5, padx=10, pady=10)
        entry.grid_configure(columnspan=5)
        history_visible = True


clear_hist_btn = ctk.CTkButton(history_frame, text="Clear History", command=clear_history, width=200)
clear_hist_btn.grid(row=1, column=0, columnspan=2, pady=5)

def add_to_entry(value):
    entry.insert("end", value)

def clear_entry():
    entry.delete(0, "end")

def calculate():
    try:
        expr = entry.get().replace("√", "math.sqrt").replace("sin", "math.sin") \
            .replace("cos", "math.cos").replace("tan", "math.tan").replace("log", "math.log10")
        result = eval(expr)
        history_list.configure(state="normal")
        history_list.insert("end", f"{entry.get()} = {result}\n")
        history_list.configure(state="disabled")
        history_list.yview("end")
        entry.delete(0, "end")
        entry.insert("end", str(result))
    except Exception as e:
        entry.delete(0, "end")
        entry.insert("end", "Error")


buttons = []
buttons_dict = {}

btn_texts = [
    ['7', '8', '9', '/', 'sin', 'cos'],
    ['4', '5', '6', '*', 'tan', 'log'],
    ['1', '2', '3', '-', '√', 'C'],
    ['0', '.', '=', '+', 'History', ''],
]

def create_buttons():
    global buttons, buttons_dict
    for widget in buttons:
        widget.destroy()
    buttons.clear()
    buttons_dict.clear()
    
    for r, row in enumerate(btn_texts, start=1):
        for c, text in enumerate(row):
            if text == "":
                continue
            if text == "=":
                b = ctk.CTkButton(app, text=text, command=calculate,
                                   width=80, height=50, fg_color=selected_color)
            elif text == "C":
                b = ctk.CTkButton(app, text=text, command=clear_entry,
                                   width=80, height=50, fg_color="red", hover_color="darkred")
            elif text == "History":
                b = ctk.CTkButton(app, text=text, command=toggle_history,
                                   width=170, height=50, fg_color="gray")
                b.grid(row=r, column=c, columnspan=2, padx=5, pady=5)  # 2 sütun kaplıyor
                buttons.append(b)
                buttons_dict[text] = b
                continue
            else:
                b = ctk.CTkButton(app, text=text, command=lambda t=text: add_to_entry(t),
                                   width=80, height=50, fg_color=selected_color)
            b.grid(row=r, column=c, padx=5, pady=5)
            buttons.append(b)
            buttons_dict[text] = b

def change_color(choice):
    global selected_color
    selected_color = choice
    create_buttons()


def change_mode(choice):
    ctk.set_appearance_mode(choice)

settings_bar = ctk.CTkFrame(app, height=50)
settings_bar.grid(row=6, column=0, columnspan=6, pady=15, sticky="we")

color_label = ctk.CTkLabel(settings_bar, text="Theme Color:")
color_label.pack(side="left", padx=10)

color_menu = ctk.CTkOptionMenu(settings_bar, values=colors, command=change_color)
color_menu.pack(side="left", padx=5)

mode_label = ctk.CTkLabel(settings_bar, text="Mode:")
mode_label.pack(side="left", padx=20)

mode_menu = ctk.CTkOptionMenu(settings_bar, values=modes, command=change_mode)
mode_menu.pack(side="left", padx=5)

create_buttons()

app.mainloop()
