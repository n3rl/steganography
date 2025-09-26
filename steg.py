# ignore this file, it's just a tool I made so I can see how easy it is to detect the steganography
img_file = r"C:\Users\karlp\Desktop\card.PNG"
out_file = r"steg.png"

from PIL import Image

def unpack(r, g, b, *a):
    return r, g, b


def steg(im):
    out = im.copy()
    width, height = im.size
    x, y = 0, 0
    for y in range(height):
        for x in range(width):
            r, g, b = unpack(*im.getpixel((x, y)))
            out.putpixel((x, y), (r % 4 * 63, g % 4 * 63, b % 4 * 63))

            x += 1
            if x == width:
                x = 0
                y += 1
    out.show()
    return out


if __name__ == "__main__":
    im = Image.open(img_file)
    out = steg(im)
    out.save(out_file, "PNG")
