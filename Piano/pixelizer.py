from PIL import Image
 
notes = [579,844,881,893,925,962,990,1004,1036,1072,1085,1116,1154,1181,1196]

# creating a image object
im = Image.open("FallingNotes2.png")
px = im.load()

coordinate = x, y = 579, 165
coordinate2 = x, y = 962, 165
coordinate3 = x, y = 1004, 165

# using getpixel method
print (im.getpixel(coordinate))
print (im.getpixel(coordinate2))
print (im.getpixel(coordinate3))