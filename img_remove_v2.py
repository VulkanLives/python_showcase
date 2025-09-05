from os import path, walk
import platform
from rembg import remove

from PIL import Image

import img_bank as ib

#root = ctk.CTk ()

os_name = platform.system()
bg_image_bank = []
num = 0
pngFilesx = []
jpeg_imgsx = 0
return_path = ""
bg_img_path = r'.\app_images\dice\pngs'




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
            ipath = r'.\app_images\dice\pngs'
        else:
            ipath = r'./app_images/dice/pngs'

        print(ipath)
        for dirpath, dirnames, filenames in walk(str(ipath)):  # +'/backgrounds'))

             for filename in filenames:
                if filename.endswith((".png", ".jpg", ".jpeg")):
        #             pngFilesx.append(filename)
                      bg_image_bank.append(path.join(dirpath, filename))


        # Store path of the image in the variable input_path
        input_path = r'../app_images_old/button_imgs/3arrow_right.png'

        # Store path of the output image in the variable output_path
        output_path = "../app_images_old/button_imgs/3arrow_right3.png"

        # Processing the image
        input = Image.open(input_path)

        # Removing the background from the given Image
        output = remove(input)

        # Saving the image in the given path
        output.save(output_path)
BgImgBank()

#
# root.mainloop()








