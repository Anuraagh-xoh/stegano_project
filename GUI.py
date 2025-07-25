import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

class SteganographyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Steganography Tool")
        self.root.geometry("600x400")
        self.image_path = None

        # Title
        tk.Label(root, text="Image Steganography", font=("Helvetica", 18)).pack(pady=10)

        # Buttons
        tk.Button(root, text="Encode Message", width=20, command=self.encode_ui).pack(pady=10)
        tk.Button(root, text="Decode Message", width=20, command=self.decode_ui).pack(pady=10)

    def pix_val(self, image):
        with Image.open(image) as im:
            return list(im.getdata())

    def genData(self, data):
        return [format(ord(i), '08b') for i in data]

    def modPix(self, pix, data):
        datalist = self.genData(data)
        lendata = len(datalist)
        imdata = iter(pix)

        for i in range(lendata):
            pixels = [value for value in imdata.__next__()[:3] +
                      imdata.__next__()[:3] +
                      imdata.__next__()[:3]]

            for j in range(8):
                if (datalist[i][j] == '0' and pixels[j] % 2 != 0):
                    pixels[j] -= 1
                elif (datalist[i][j] == '1' and pixels[j] % 2 == 0):
                    pixels[j] = pixels[j] - 1 if pixels[j] != 0 else pixels[j] + 1

            if i == lendata - 1:
                if pixels[-1] % 2 == 0:
                    pixels[-1] = pixels[-1] - 1 if pixels[-1] != 0 else pixels[-1] + 1
            else:
                if pixels[-1] % 2 != 0:
                    pixels[-1] -= 1

            yield tuple(pixels[:3])
            yield tuple(pixels[3:6])
            yield tuple(pixels[6:9])

    def encode_enc(self, newimg, data):
        w, h = newimg.size
        x, y = 0, 0

        for pixel in self.modPix(self.pix_val(self.image_path), data):
            newimg.putpixel((x, y), pixel)
            x += 1
            if x == w:
                x = 0
                y += 1

    def encode_ui(self):
        self.image_path = filedialog.askopenfilename(title="Choose image to hide message in")
        if not self.image_path:
            return

        top = tk.Toplevel(self.root)
        top.title("Encode Message")
        top.geometry("500x250")

        tk.Label(top, text="Enter secret message:").pack(pady=10)
        message_entry = tk.Entry(top, width=50)
        message_entry.pack(pady=10)

        def save_encoded():
            data = message_entry.get()
            if not data:
                messagebox.showerror("Error", "Message cannot be empty.")
                return

            with Image.open(self.image_path) as img:
                newimg = img.copy()
                self.encode_enc(newimg, data)

                save_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                         filetypes=[("PNG files", "*.png")],
                                                         title="Save encoded image")
                if save_path:
                    newimg.save(save_path, format='PNG')
                    messagebox.showinfo("Success", "Image saved with encoded message!")

        tk.Button(top, text="Encode and Save Image", command=save_encoded).pack(pady=20)

    def decode(self):
        pixel_values = self.pix_val(self.image_path)
        data = ''
        imgdata = iter(pixel_values)

        while True:
            pixels = [value for value in imgdata.__next__()[:3] +
                      imgdata.__next__()[:3] +
                      imgdata.__next__()[:3]]

            binstr = ''.join('0' if i % 2 == 0 else '1' for i in pixels[:8])
            data += chr(int(binstr, 2))

            if pixels[-1] % 2 != 0:
                return data

    def decode_ui(self):
        self.image_path = filedialog.askopenfilename(title="Choose encoded image")
        if not self.image_path:
            return

        try:
            hidden_msg = self.decode()
            messagebox.showinfo("Decoded Message", f"Message: {hidden_msg}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to decode image.\n{str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SteganographyGUI(root)
    root.mainloop()
