import cv2
import numpy as np
from timeit import timeit

from .python_color2sepia import sepia_filter as python_sepia_filter

# The matrix for creating a sepia verison of an image, in RGB format
sepia_matrix = np.array([[ 0.393 , 0.769 , 0.189] , [ 0.349 , 0.686 , 0.168] ,[ 0.272 , 0.534 , 0.131]])

"""
Create a sepia image from a 3 dimensional iterable of RGB values using numpy
vectorized functions
Arguments:
image: 3D array- or list-like of shape (height, width, colour_channel)

Returns:
3D list of same shape as "image" argument containing sepia values for the image
"""
def sepia_filter(image, level=1):
    local_sm = (1 - level) * np.eye(3) + level * sepia_matrix
    sepia_image = np.matmul(image, local_sm.T)
    sepia_image[sepia_image > 255] = 255
    return sepia_image

if __name__ == "__main__":
    # Read image file
    fname = "rain.jpg"
    image = cv2.imread(fname)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Create gray scale version of rain.jpg with suffix _sepia
    # List output by sepia_filter has to be converted to a numpy array of uint8s before being written to an image
    cv2.imwrite(fname.replace('.', '_sepia.'), cv2.cvtColor(np.array(sepia_filter(image)).astype("uint8"), cv2.COLOR_RGB2BGR))
    
    # Time the function using rain.jpg
    n = 3
    avg_time = timeit(lambda: sepia_filter(image), number=n) / n
    avg_time_python = timeit(lambda: python_sepia_filter(image), number=n) / n

    # Print nicely formatted output, ready to be written to the report file
    print("Timing: numpy_color2gray")
    print(f"Average runtime running numpy_color2gray after {n} runs: {avg_time:.6f} s")
    print(f"Average runtime running of numpy_color2gray is {avg_time_python / avg_time:.6f} times faster than python_color2gray")
    print(f"Timing performed using: {image.shape}")
