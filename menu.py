from tkinter import *
from tkinter import messagebox
import tkinter as tk
import customtkinter as ctk
import subprocess

root = ctk.CTk()

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")
root.geometry("300x300")

main_frame = ctk.CTkFrame(master=root, fg_color="khaki3", border_width=2, border_color="black")
main_frame.pack()

def tta_launch():
    subprocess.call(["python", "tta_app.py"])
def tta_version_bank():
    subprocess.call(["python", "python_showcase/tta/dice_roller_menu.py"])
def tta_workshop():
    subprocess.call(["python", "numpy_work/numpy_roller_working.py"])

def todo_list():
    todo_window = ctk.CTkToplevel(root, fg_color="white")
    todo_window.title("tasks done that need to added")
    todo_window.geometry("400x200")
    todo_window.resizable(False, True)  # Width, Height
    done_btn = ctk.CTkButton(master=todo_window, text="done", width=100)
    done_btn.grid(row=2, column=1)
    todo_btn = ctk.CTkButton(master=todo_window, text="Need to do", width=100)
    todo_btn.grid(row=3, column=1)


#tta_app_btn = ctk.CTkButton(master=main_frame, text="Dice Roller (Quick Load)", command=lambda :dice_win("roll_it"))


# dice_rollers_btn = ctk.CTkButton(master=main_frame, text="Dice Roller Menu", command=lambda :dice_win("roll_it"))
# dice_rollers_btn.pack(pady=5)
app_launch_btn = ctk.CTkButton(master=main_frame, text="TableTop Allie (TTA)",command= tta_launch).pack(pady=5)
app_versions_btn = ctk.CTkButton(master=main_frame, text="TTA Version Bank",command= tta_version_bank).pack(pady=5)
tta_work_btn = ctk.CTkButton(master=main_frame, text="Dice Roller (Quick Load)", command=tta_workshop)
tta_work_btn.pack(pady=5)
tkiner_examples_btn = ctk.CTkButton(master=main_frame, text="Tkinter exercises",command= tta_launch).pack(pady=5)
todo_list = ctk.CTkButton(master=main_frame, text="To Do list", command=todo_list).pack(pady=5)
image_work_btn = ctk.CTkButton(master=main_frame, text="Image Work").pack(pady=5)


root.mainloop()