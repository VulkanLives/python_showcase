from os import path, walk
import platform
from random import randint, random

import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

from customtkinter import CTkImage

#root = ctk.CTk ()

os_name = platform.system()
bg_image_bank = []
num = 0
pngFilesx = []
jpeg_imgsx = 0
return_path = ""
bg_img_path = r'../app_images_old\backgrounds_thumb'
# ctk.set_appearance_mode ("system")
# ctk.set_default_color_theme ("dark-blue")
# root.title ("TTA: Hits & Wounds Roller")
# root.geometry ("750x400+0+0")




class BgImgBank:
    def __init__(self, num=0):
        #  def __init__(self, number=str, occurance_list=None, roll_order=None):
        # self. = []
        self.pngFilesx = pngFilesx
        self.bg_image_bank = bg_image_bank
        bg_image_bank.clear()
        self.num = num
        # self. =
        self.jpeg_imgsx = jpeg_imgsx
        ipath = ""

        if os_name == "Windows":
            ipath = r'.\app_images\backgrounds_thumb'
        else:
            ipath = r'./app_images/backgrounds_thumb'

        print(ipath)
        for dirpath, dirnames, filenames in walk(str(ipath)):  # +'/backgrounds_thumb'))

             for filename in filenames:
                if filename.endswith((".png", ".jpg", ".jpeg")):
        #             pngFilesx.append(filename)
                      bg_image_bank.append(path.join(dirpath, filename))

        #random_path = str (self.bg_image_bank[(randint (0, bgs_num))])
     #   print (random_path)
    #     preset_img = CTkImage (Image.open (random_path), size=(750, 400))
    #     test_frame = ctk.CTkFrame (master=root, fg_color="green", border_color="black", height=int (root.winfo_height ()),
    #     width=int (root.winfo_width ())
    #     )
    #     test_frame.pack (side="top", fill="both", expand=True)
    #     ctk.CTkLabel (master=test_frame, fg_color="dark olive green", text=str (random_path), image=preset_img,
    #     bg_color="dark olive green", text_color="white",
    #     width=int (test_frame.winfo_width ()), height=int (test_frame.winfo_height ())
    # ).grid (row=1, column=1, sticky="W", pady=2, padx=2)


BgImgBank()

#
# root.mainloop()








