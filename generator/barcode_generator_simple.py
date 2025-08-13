import barcode
from barcode.writer import ImageWriter

# Replace with your data
barcode_data_dict = {"Hello Everyone"}

barcode_data = str(barcode_data_dict)
print("Input Data: ", barcode_data)


# Select the type of barcode (e.g., 'ean13', 'ean8', 'isbn13', 'upc', 'code39')
barcode_type = barcode.get_barcode_class('code128')

# Creating the barcode
barcode_obj = barcode_type(barcode_data, writer = ImageWriter())


# ##### Finally we save the generated bar code with a filename 'example_barcode'


# Saving the barcode as an image
barcode_file = barcode_obj.save("Barcode")


import cv2
import matplotlib.pyplot as plt
plt.imshow(cv2.imread(barcode_file))

