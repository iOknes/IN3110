from cv2 import imread, imwrite

from .numpy_color2gray import grayscale_filter as numpy_grayscale_filter
from .numpy_color2sepia import sepia_filter as numpy_sepia_filter
from .numba_color2gray import grayscale_filter as numba_grayscale_filter
from .numba_color2sepia import sepia_filter as numba_sepia_filter
from .python_color2gray import grayscale_filter as python_grayscale_filter
from .python_color2sepia import sepia_filter as python_sepia_filter

def grayscale_filter(image, implementation="numpy"):
    if implementation in ["numpy", "np"]:
        return numpy_grayscale_filter(image)
    elif implementation in ["numba", "nb", "jit"]:
        return numba_grayscale_filter(image)
    elif implementation in ["python", "py"]:
        return python_grayscale_filter(image)
    else:
        return numpy_grayscale_filter(image)

def sepia_filter(image, level=1, implementation="numpy"):
    if implementation in ["numpy", "np"]:
        return numpy_sepia_filter(image, level=level)
    elif implementation in ["numba", "nb", "jit"]:
        return numba_sepia_filter(image, level=level)
    elif implementation in ["python", "py"]:
        return python_sepia_filter(image, level=level)
    else:
        return numpy_sepia_filter(image, level=level)

def grayscale_image(input_filename, output_filename=None):
    img = imread(input_filename)
    img_gray = numpy_grayscale_filter(img).astype("uint8")
    if isinstance(output_filename, str):
        imwrite(output_filename, img_gray)
    return img_gray

def sepia_image(input_filename, output_filename=None):
    img = imread(input_filename)
    img_sepia = numpy_grayscale_filter(img).astype("uint8")
    if isinstance(output_filename, str):
        imwrite(output_filename, img_sepia)
    return img_sepia
