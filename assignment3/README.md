# README.md - assignment 3

## Prerequisites

- Python 3.6 or later
- Pytest

## Functionality

The Array class is instanciated with a tuple of ints describing its shape as its
first argument, and a following number of arguments for the elements in the 
array. The number of element-arguments must be equal to the product of the 
shapes elements.

The array has a uniform datatype. If the porvided elements are of different data
types, the first provided element decides the type for the entire array. All
arguments will then be converted at initialization of the array. The chosen data
type is stored in the Array class instances attribute `dtype`.

Arrays may be added, subtracted or multiplied, as well as compared, either in
their entirety or element wise. Arithmatic may be done between either two arrays
element wise, or a number and an array, also element wise.

When comparing entire arrays, single booleans are returned. When comparing
arrays element wise, an array of booleans are returned.

The arrays may also be indexed using tuples. If a tuple of the same length as 
the shape tuple of the array is used for indexing, a single value of the arrays
data type is returned. If the tuple is not long enough, an array of all elements
that correspond to the given indexes are returned.

## Missing Functionality

Slicing of arrays, I.E. indexing only the 1st and 3rd dimension, returning 
everything in the 2nd dimension matching the given 1st and 3rd dimension indexes
is not supported.

Creating strings of arrays of higher dimension than 2 is not supported.

No form of reshaping or transposistioning is implemented.

Explicit declaration of arrays data type is not supported.

## Usage

To run the provided tests for the class, simply run pytest at the assignment3/
directory where the files `array.py` and `test_Arraypy` files are located. This
should run a total of 21 tests.
