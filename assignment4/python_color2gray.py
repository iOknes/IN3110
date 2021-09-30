import cv2
import numpy as np
from timeit import timeit

# The weights for grayscaling the image, in BGR format
bgr_weights = [0.07, 0.21, 0.72]

"""
Create a grayscale image from a 3 dimensional iterable of RGB values
Arguments:
image: 3D array- or list-like of shape (height, width, colour_channel)

Returns:
2D list of shape (height, width) containing grayscale values for the image
"""
def grayscale_filter(image):
    shape = (len(image), len(image[0]))
    output = [([0] * shape[1]).copy() for i in range(shape[0])]
    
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
    time = timeit(lambda: grayscale_filter(image), number=n)
    avg_time = time / n

    # Print nicely formatted output, ready to be written to the report file
    print("Timing: python_color2gray")
    print(f"Average runtime running python_color2gray after {n} runs: {avg_time:.6f} s")
    print(f"Timing performed using: {image.shape}")
