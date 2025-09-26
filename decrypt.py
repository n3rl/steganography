##d#################################################################################################################

from PIL import Image
import re

# opens the image file

# returns the least 2 bits of a color
def least(color):
    return format(color, "#04b")[-2:]


# returns the message encoded in the rgb values of a single pixel
def getlets(r, g, b, *a):
    r, g, b = least(r), least(g), least(b)
    return r + g + b


# loops over all pixels, concatenates the message bits until the
# string "!!!END!!!" is reached (this is automatically added to the
# message by encrypt.py). Then it converts the bits into text.

def decrypt(im):
    msg = ""
    text = ""
    width, height = im.size
    for y in range(height):
        for x in range(width):
            msg += getlets(*im.getpixel((x, y)))

    for let in re.findall('..?.?.?.?.?.?', msg):
        text += chr(int(let, 2))
        if text[-9:] == "!!!END!!!":
            return text[:-9]
    return ""


if __name__ == "__main__":
    img_file = "output.PNG"
    save_to = "decoded_message.txt"

    im = Image.open(img_file)
    print("decrypting...\n")
    with open(save_to, 'w') as file:
        text = decrypt(im)
        if text == "":
            print("hm. this image does not seem to have been encrypted using the tool I made."
                  "there is probably lots of random junk in the file.\n{}".format(save_to))
        else:
            file.write(text)
            print('decryption successful! the text file is saved to the location specified:\n{}'.format(save_to))
        input("press enter to continue.")