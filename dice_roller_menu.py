import random
import subprocess
import customtkinter as ctk
import PIL
from CTkToolTip import CTkToolTip
from PIL import Image
import tta.img_classes.bg_img_bank as backgrounds
import tkinter as tk

#customtkinter.set_appearance_mode("light")
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#functions for buttons

def roller_hnw_v1():
    subprocess.call(["python", "dice_roller_hnw_basic.py"])

def roller_hnw_v1_1():
    subprocess.call(["python", "dice_roller_hnw_basic_v2.py"])

def roller_hnw_v2():
    subprocess.call(["python", "dice_roller_nhw_advanced.py"])

def roller_hnw_v2_1():
    subprocess.call(["python", "dice_roller_nhw_advanced_v2.py"])

def roller_hnw_v3():
    subprocess.call(["python", "dice_roller_nhw_advanced_v3.py"])

def roller_hnw_v4():
    subprocess.call(["python", "dice_roller_nhw_advanced_v4.py"])

def roller_hnw_v4_1():
    subprocess.call(["python", "dice_roller_nhw_advanced_v4_1.py"])

def mini_roller_hnw_v1():
    subprocess.call(["python", "mini_roller_v1.py"])

root = ctk.CTk()


backgrounds.BgImgBank ()
bg_count = backgrounds.bg_image_bank.__len__()
print("bg_count" + str(bg_count))
x = random.randint(0, bg_count-1)
rand_img_path =  str (backgrounds.bg_image_bank[x])
#image = PhotoImage(file =rand_img_path)

#image = PIL.Image.open("../app_images/backgrounds/mem_bg.png")
image = PIL.Image.open(rand_img_path)

background_image = ctk.CTkImage(image, size=(800, 600))

root.title("TTA Version Menu")
root.geometry("500x500")


#allow resizing of image with window
def bg_resizer(e):
    if e.widget is root:
        i = ctk.CTkImage(image, size=(e.width, e.height))
        bg_lbl.configure(text="", image=i)

def about():
    about_win = ctk.CTkToplevel(root, fg_color="white")
    about_win.title("TableTop Allie (TTA)")
    about_win.geometry("400x200+800+100")
    about_win.resizable(True, True)  # Width, He

    about_frame = ctk.CTkFrame(  master=about_win, fg_color="dark olive green", width=400, height=200,
            border_color="black"
        )
    about_frame.pack ()

    about_label = ctk.CTkLabel(about_frame,
                                text="TableTop Allie is a pet project using Python. \n Below a different verions of the application as it grows more complicated",
                                bg_color="transparent")
    about_label.pack(padx=20, pady=20, anchor="w")

    # Create a bg label for Image background
bg_lbl = ctk.CTkLabel(root, text="", image=background_image)
bg_lbl.place(x=0, y=0)




my_menu = tk.Menu (root)
# Create a category item  menu
file_menu = tk.Menu (my_menu, tearoff=0)
my_menu.add_cascade (label="File", menu=file_menu)
file_menu.add_command (label="Exit", command=root.quit)

help_menu = tk.Menu (my_menu, tearoff=0)
my_menu.add_cascade (label="Help", menu=help_menu)
help_menu.add_checkbutton (
    label="About", onvalue=1, offvalue=0, command=about
)

view_menu = tk.Menu (my_menu, tearoff=0)

root.config (menu=my_menu)

#create navigation buttons
lbl =  ctk.CTkLabel(root,text="").pack(anchor = "w",padx = 15,pady=1)
rolldice_lite_btn = ctk.CTkButton( root, text="Hit & Wound Roller \nV1.0", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25, command=roller_hnw_v1)
rolldice_lite_btn.pack(anchor = "w",padx = 15,pady=8)
rolldice_lite_btn_tip = CTkToolTip(rolldice_lite_btn,
           message="Rolls dice from user input, shows result of roll both in order the dice were rolled,     \n also show results that math or surpass a result of a user defined number,    \nthen rolls the successuful dice automatically for a secondary roll    \n \n Next displays that result in the same this version is limited will always auto roll the second roll",
            padding= (10,10),x_offset= 0)

mini_roller_v1 = ctk.CTkButton( root, text="Compact Roller V1", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25,command=mini_roller_hnw_v1)
mini_roller_v1.pack(anchor = "e",padx = 1,pady=8)
mini_roller_v1_tip = CTkToolTip(mini_roller_v1, message="Compact version for quicker games or use on mobiles")

rolldice_attack = ctk.CTkButton( root, text="Hit & Wound Roller \nV 1.1", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25, command=roller_hnw_v1_1)
rolldice_attack.pack(anchor = "w",padx = 15,pady=8)
rolldice_attack_tip = CTkToolTip(rolldice_attack,
           message="added icons for hit and wound results")
dice_roll_adv_btn = ctk.CTkButton( root, text="Hit & Wound Roller \nV 2.0", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25,command=roller_hnw_v2)
dice_roll_adv_btn.pack(anchor = "w",padx = 15,pady=8)
dice_roll_adv_btn_tip = CTkToolTip(dice_roll_adv_btn,
           message="User able to choose ROLL TO HIT and ROLL WOUND functionality")

dice_roll_adv_btn_v2 = ctk.CTkButton( root, text="Hit & Wound Roller \nV 2.1", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25,command=roller_hnw_v2_1)
dice_roll_adv_btn_v2.pack(anchor = "w",padx = 15,pady=8)
dice_roll_adv_btn_v2_tip = CTkToolTip(dice_roll_adv_btn_v2,
           message="Changed user entry to SpinBox and added additional Wound & Hit Icons in prep for later versions\n, bad colour scheme is for debugging purposes")
dice_roll_adv_btn_v3 = ctk.CTkButton( root, text="Hit & Wound Roller \nV 3.0", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25,command=roller_hnw_v3)
dice_roll_adv_btn_v3.pack(anchor = "w",padx = 15,pady=8)
dice_roll_adv_btn_v3_tip = CTkToolTip(dice_roll_adv_btn_v3,
           message="Changed user entry to SpinBox.           \nAdded additional Wound & Hit Icons in prep for later versions.\n\n Bad colour scheme is for debugging purposes", delay = 0.2, follow = False, x_offset = +20,y_offset = +10, wraplength= 190)


dice_roll_adv_btn_v4 = ctk.CTkButton( root, text="Hit & Wound Roller \nV 4.0", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25,command=roller_hnw_v4)
dice_roll_adv_btn_v4.pack(anchor = "w",padx = 15,pady=8)
dice_roll_adv_btn_v4_tip = CTkToolTip(dice_roll_adv_btn_v4,
           message="Big steps made in customising how results are displayed,\n before introduction of mini-view mode v1")

dice_roll_adv_btn_v4_1 = ctk.CTkButton( root, text="Hit & Wound Roller \nV 4.1", border_color= "orange",border_width=3,font=("Helvetica", 20),height=28, width=25,command=roller_hnw_v4_1)
dice_roll_adv_btn_v4_1.pack(anchor = "w",padx = 15,pady=8)
dice_roll_adv_btn_v4_1_tip = CTkToolTip(dice_roll_adv_btn_v4_1,
           message="Just v4 but tidied up a little")




root.bind("<Configure>", bg_resizer)
root.mainloop()