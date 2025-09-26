########################################################################################################################
#                                              ---IMPORTANT STUFF HERE---
# this is a program that takes in an image and a text file and uses steganography to embed the message in the image.


img_file = r"input.jpg"  # path to the image (supports PNG and JPEG)**
msg_file = r"message.txt"  # a txt file containing the message you want to encrypt**
save_to = r"output.PNG"  # path to the new file.^^

#   footnotes:
#   **  with file paths, make sure you either put a r before the open quote or have double backslashes.
#       Also, always make sure to include the "C:\" directory as the first thing.
#       ex: r"C:\Users\karlp\Desktop\usaco\New folder\Capture.PNG"
#                         ---OR---
#       ex: "C:\\Users\\karlp\\Desktop\\usaco\\New folder\\Capture.PNG"
#
#   ^^  be very careful with this. Make sure the directory (1) exists, and (2) doesn't contain a file of the same name,
#       because this program will automatically overwrite it and not ask you for permission.
########################################################################################################################

from PIL import Image
import re
import os
# from decrypt import decrypt
# from steg import steg

preview_length = 50

# opening image, making a copy to write over to create final image
print("loading the image...\n{}\n".format(img_file))
try:
    im = Image.open(img_file)
    # input("press enter to display the image.\nafterwards, cancel out of the viewer to continue.")
    # print("displaying the image...\n")
    # im.show()
except FileNotFoundError:
    print("the file {} does not exist.".format(img_file))
    input("press enter to cancel.")
    quit()
out = im.copy()

# obtaining and processing the file format (right now supports JPEG and PNG)
img_format = img_file.split('.')[-1].lower()
isRGB, isRGBA = False, False
if len(im.getpixel((0,0))) == 3:
    isRGB = True
elif len(im.getpixel((0,0))) == 4:
    isRGBA = True

# converting the message to binary
print("loading the message...")
try:
    msg = open(msg_file, 'rb').read().decode('ASCII', 'ignore') + "!!!END!!!"
except FileNotFoundError:
    print("the file {} does not exist.".format(img_file))
    input("press enter to cancel.")
    quit()
msg_bin = ""
for let in msg:
    msg_bin += format(ord(let), "#09b")[2:]

# determining whether the message will fit
width, height = im.size
max_bits = width * height * 6
m = "this image can hold {} bits. ".format(max_bits)
m += 'Your message is {} bits. '.format(len(msg_bin))
if len(msg_bin) > max_bits:
    print(m + "Too long.\n[this includes a 9-character tag added on the end]\n")
    a = input("press enter to exit.")
    quit()
else:
    print(m + "It will fit.\n")

# breaking the message into bits of 6 characters,
# which are then broken into 3 pieces of 2 characters each.
# this is to make it easier to insert 2 digits into r, g, and
# b, respectively.
msg_bin = re.findall('..?.?.?.?.?', msg_bin)
msg_bin[-1] += "0" * (6 - len(msg_bin[-1]))
msg_bin = [(let[:2], let[2:4], let[4:]) for let in msg_bin]


# a function that returns RGB values
def getcolor(im, x, y):
    if isRGBA:
        r, g, b, a = im.getpixel((x, y))
    elif isRGB:
        r, g, b = im.getpixel((x, y))
        a = None
    return r, g, b, a


# a function to replace the least bits of the
# RGB values with a part of the message
def change(r, g, b, l1, l2, l3):
    r = int(format(r, "#09b")[:-2] + l1, 2)
    g = int(format(g, "#09b")[:-2] + l2, 2)
    b = int(format(b, "#09b")[:-2] + l3, 2)
    return r, g, b


# a function to update the current pixel with the
# updated RGB values
def putcolor(im, x, y, r, g, b, a=None):
    if a == None:
        out.putpixel((x, y), (r, g, b))
        return
    out.putpixel((x, y), (r, g, b, a))
    return


# running the loop (inserting message bits into each pixel)

print("editing the image...\n")
x, y = 0, 0
for count in range(len(msg_bin)):
        r, g, b, a = getcolor(im, x, y)
        r, g, b = change(r, g, b, *msg_bin[count])
        putcolor(im, x, y, *(r, g, b, a))

        x += 1
        if x == width:
            x = 0
            y += 1
# print("editing the image...\n")
# x, y = 0, 0
# count = 0
# for y in range(height):
#     for x in range(width):
#         r, g, b, a = getcolor(im, x, y)
#         r, g, b = change(r, g, b, *msg_bin[count])
#         putcolor(im, x, y, *(r, g, b, a))
#
#         x += 1
#         count += 1
#         if x == width:
#             x = 0
#             y += 1
#         count %= len(msg_bin)

# saving and displaying the edited image
print('done! saved to:\n{}\n'.format(save_to))
out.save(save_to)
# print('first {} characters of the decrypted message:\n'.format(preview_length))
# print(decrypt(out)[:preview_length])
# print('---\n')
# input("Press enter to exit.")
#
# ans = input("view the image? respond with 'y' to confirm, anything else to cancel.\n")
# if ans == 'y':
#     print("displaying image...\nexit the window to continue.\n\n")
#     out.show()
#     ans = input("view the steganography? respond with 'y' to confirm, anything else to cancel.\n")
#
# if ans == 'y':
#     print("viewing the steganography...")
#     steg(out)
