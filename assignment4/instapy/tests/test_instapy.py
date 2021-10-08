import os, sys
import numpy as np
from cv2 import imread, imwrite

# Import functions to test from parent dir
currentdir = os.path.dirname(os.path.realpath(__file__))
parentdir = os.path.dirname(currentdir)
sys.path.append(parentdir)

from src.instapy.__init__ import *

"""
Run tests for all implementations of the grayscale filter
"""
def test_instapy_grayscale_filters():
    img = np.random.randint(0, 255, size=(32, 32, 3))
    
    imwrite(f"{currentdir}/test_img_grayscale.jpg", img)
    
    np_gray = grayscale_filter(img, implementation="np").astype("uint8")
    nb_gray = np.array(grayscale_filter(img, implementation="nb")).astype("uint8")
    py_gray = np.array(grayscale_filter(img, implementation="py")).astype("uint8")
    
    imwrite(f"{currentdir}/test_img_grayscale_numpy.jpg", np_gray)
    imwrite(f"{currentdir}/test_img_grayscale_numba.jpg", nb_gray)
    imwrite(f"{currentdir}/test_img_grayscale_python.jpg", py_gray)

    np_read = imread(f"{currentdir}/test_img_grayscale_numpy.jpg")
    nb_read = imread(f"{currentdir}/test_img_grayscale_numba.jpg")
    py_read = imread(f"{currentdir}/test_img_grayscale_python.jpg")
    
    h, w = np.random.randint(0, 31, size=(2,))
    
    assert np.all(np_read[h, w] == np_read[h, w, 0])
    assert np.all(nb_read[h, w] == nb_read[h, w, 0])
    assert np.all(py_read[h, w] == py_read[h, w, 0])

"""
Run tests for all implementations of the sepia filter
"""
def test_instapy_sepia_filters():
    img = np.random.randint(0, 255, size=(32, 32, 3))
    sepia_matrix = np.array([[ 0.393 , 0.769 , 0.189] , [ 0.349 , 0.686 , 0.168] ,[ 0.272 , 0.534 , 0.131]])
    
    imwrite(f"{currentdir}/test_img_sepia.jpg", img)
    
    np_sepia = sepia_filter(img, implementation="np").astype("uint8")
    nb_sepia = np.array(sepia_filter(img, implementation="nb")).astype("uint8")
    py_sepia = np.array(sepia_filter(img, implementation="py")).astype("uint8")
    
    imwrite(f"{currentdir}/test_img_sepia_numpy.jpg", np_sepia)
    imwrite(f"{currentdir}/test_img_sepia_numba.jpg", nb_sepia)
    imwrite(f"{currentdir}/test_img_sepia_python.jpg", py_sepia)
    
    h, w = np.random.randint(0, 31, size=(2,))
    expected = np.matmul(sepia_matrix, img[h, w]).astype("uint8")
    expected[expected > 255] = 255

    assert np.all(expected == np_sepia[h, w])
    assert np.all(expected == nb_sepia[h, w])
    assert np.all(expected == py_sepia[h, w])
