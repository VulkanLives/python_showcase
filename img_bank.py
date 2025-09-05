from os import path, walk
import platform
import cv2
from rembg import remove
from PIL import Image



os_name = platform.system()
bg_image_bank = []
num = 0
pngFilesx = []
jpeg_imgsx = 0
return_path = ""
bg_img_path = r'.\app_images\dice\pngs'
# ctk.set_appearance_mode ("system")
# ctk.set_default_color_theme ("dark-blue")
# root.title ("TTA: Hits & Wounds Roller")
# root.geometry ("750x400+0+0")




class ImgBank:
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
            ipath = r'.\blue_di'
            opath = r'.\blue_di\new'
        else:
            ipath = r'./blue_di'
            opath = r'./blue_di/new'

        print(ipath)
        for dirpath, dirnames, filenames in walk(str(ipath)):  # +'/backgrounds'))
             i = 0
             for filename in filenames:
                if filename.endswith((".png", ".jpg", ".jpeg")):
        #             pngFilesx.append(filename)
                      bg_image_bank.append(path.join(dirpath, filename))
                      input = Image.open(path.join(dirpath, filename))
                      print(str(input)+"input")
                      print(bg_image_bank[i])
                      output = remove(input)
                      print("output" + str(output))
                      output.save(opath)
                      i+=1

        # for i in range (bg_image_bank.__len__()):
        #     # Store path of the image in the variable input_path
        #     # input_path = bg_image_bank
        #     print("i = "+str(i))
        #     print("bg_img_path" +str(ipath)+"/New")
        #     print("bg_img_bank" +str(bg_image_bank[i]))
        #
        #
        #     # Store path of the output image in the variable output_path
        #   #  output_path = str(ipath[i]+"")
        #
        #     # Processing the image
        #     input = Image.open(input_path)
        #
        #     # Removing the background from the given Image
         #   output = remove(input)

            # Saving the image in the given path
          #  output.save(output_path)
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


ImgBank()

#
# root.mainloop()








