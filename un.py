import unittest
from unittest.mock import patch, MagicMock
from PIL import Image
import sys

def encode_enc(image, data, img):
    pass

def encode():
    img = input("Enter image name(with extension): ")
    try:
        image = Image.open(img, 'r')
    except FileNotFoundError:
        print("Image not found try again")
        sys.exit()
    data = input("Enter message to be encoded: ")
    if len(data) == 0:
        raise ValueError("message is empty")
    newimg = image.copy()
    encode_enc(newimg, data, img)
    new_img_name = input("Enter the name of new image(save as .png extension only): ")
    newimg.save(new_img_name, str(new_img_name.split(".")[1]).upper())


class TestEncodeFunction(unittest.TestCase):
    @patch('builtins.input', side_effect=["encrypted.png", "Hello, this is a test message!", "encoded_image.png"])
    @patch('PIL.Image.open') # Patch Image.open
    @patch('sys.exit')
    @patch('builtins.print')
    @patch('un.encode_enc')
    def test_encode_successful(self, mock_encode_enc, mock_print, mock_exit, mock_image_open, mock_input):
        mock_original_image = MagicMock()
        mock_image_open.return_value = mock_original_image
        mock_copied_image = MagicMock()
        mock_original_image.copy.return_value = mock_copied_image

        encode()

        mock_image_open.assert_called_once_with("encrypted.png", 'r')
        mock_original_image.copy.assert_called_once()
        mock_encode_enc.assert_called_once_with(mock_copied_image, "Hello, this is a test message!", "encrypted.png")
        mock_copied_image.save.assert_called_once_with("encoded_image.png", "PNG")
        mock_exit.assert_not_called()
        mock_print.assert_not_called()

if __name__ == '__main__':
    unittest.main()