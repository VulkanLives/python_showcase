# Importing Required Modules
from rembg import remove

from PIL import Image

file_p = "fire_dice2"

for i in range (6):
    i+=1
    # Store path of the image in the variable input_path
    input_path = r"/dice/pngs/"+file_p+".png"
    #lastest/app_images/blue_di/blue


    # Store path of the output image in the variable output_path
    output_path = "/dice/pngs/"+file_p+".png"
    print(output_path)

    # Processing the image
    input = Image.open(input_path)

    # Removing the background from the given Image
    output = remove(input)

    #Saving the image in the given path
    output.save(output_path)
    file_p = str(i)
