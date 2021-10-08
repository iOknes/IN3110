import cv2
import numpy as np
from timeit import timeit

# The matrix for creating a sepia verison of an image, in RGB format
sepia_matrix = [[ 0.393 , 0.769 , 0.189] , [ 0.349 , 0.686 , 0.168] ,[ 0.272 , 0.534 , 0.131]]

"""
Create a sepia image from a 3 dimensional iterable of RGB values using pure
Python
Arguments:
image: 3D array- or list-like of shape (height, width, colour_channel)

Returns:
3D list of same shape as "image" argument containing sepia values for the image
"""
def sepia_filter(image, level=1):
    output = [[[0,0,0] for j in range(len(image[0]))].copy() for i in range(len(image))]
    local_sm = [[(1 - level) + level * sepia_matrix[j][i] for i in range(3)] for j in range(3)]
    
    for h, W in enumerate(image):
        for w, C in enumerate(W):
            for i, c in enumerate(C):
                sepia_c = C[0] * local_sm[i][0] + C[1] * local_sm[i][1] + C[2] * local_sm[i][2]
                output[h][w][i] = 255 if sepia_c > 255 else sepia_c
                
    return output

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
    time = timeit(lambda: sepia_filter(image), number=n)
    avg_time = time / n

    # Print nicely formatted output, ready to be written to the report file
    print("Timing: python_color2gray")
    print(f"Average runtime running python_color2gray after {n} runs: {avg_time:.6f} s")
    print(f"Timing performed using: {image.shape}")
