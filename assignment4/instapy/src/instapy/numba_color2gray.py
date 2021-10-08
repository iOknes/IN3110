import cv2
import numpy as np
from numba import jit
from timeit import timeit

from .python_color2gray import grayscale_filter as python_grayscale_filter
from .numpy_color2gray import grayscale_filter as numpy_grayscale_filter

"""
Create a grayscale image from a 3 dimensional iterable of RGB values using pure
Python, but JIT-compiled with Numba
Arguments:
image: 3D array- or list-like of shape (height, width, colour_channel)

Returns:
2D list of shape (height, width) containing grayscale values for the image
"""
@jit(nopython=True)
def grayscale_filter(image):
    # The weights for grayscaling the image, in BGR format
    # They've been moved in to the function as numba does not allow for global lists
    bgr_weights = [0.07, 0.21, 0.72]
    output = [([0] * len(image[0])).copy() for i in range(len(image))]
    
    for w, H in enumerate(image):
        for h, C in enumerate(H):
            for c, val in enumerate(C):
                output[w][h] += val * bgr_weights[c]
    return output

if __name__ == "__main__":
    # Read image file
    fname = "rain.jpg"
    image = cv2.imread(fname)
    
    # Create gray scale version of rain.jpg with suffix _grayscale
    # List output by grayscale_filter has to be converted to a numpy array of uint8s before being written to an image
    cv2.imwrite(fname.replace('.', '_grayscale.'), np.array(grayscale_filter(image)).astype("uint8"))
    
    # Time the function using rain.jpg
    n = 3
    avg_time = timeit(lambda: grayscale_filter(image), number=n) / n
    avg_time_numpy = timeit(lambda: numpy_grayscale_filter(image), number=n) / n
    avg_time_python = timeit(lambda: python_grayscale_filter(image), number=n) / n

    # Print nicely formatted output, ready to be written to the report file
    print("Timing: numba_color2gray")
    print(f"Average runtime running numba_color2gray after {n} runs: {avg_time:.6f} s")
    print(f"Average runtime running of numba_color2gray is {avg_time_python / avg_time:.3f} times faster than python_color2gray")
    print(f"Average runtime running of numba_color2gray is {avg_time_numpy / avg_time:.3f} times slower than numpy_color2gray")
    print(f"Timing performed using: {image.shape}")
