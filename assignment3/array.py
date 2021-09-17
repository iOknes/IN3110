import enum
from math import prod

class Array:

    def __init__(self, shape, *values):
        """
        
        Initialize an array of 1-dimensionality. Elements can only be of type:
        - int
        - float
        - bool
        
        Make sure that you check that your array actually is an array, which means it is homogeneous (one data type).

        Args:
            shape (tuple): shape of the array as a tuple. A 1D array with n elements will have shape = (n,).
            *values: The values in the array. These should all be the same data type. Either numeric or boolean.

        Raises:
            ValueError: If the values are not all of the same type.
            ValueError: If the number of values does not fit with the shape.
        """
        
        # Check if the elements of shape are int
        for i in shape:
            if not isinstance(i, int):
                raise ValueError("Dimension size in shape must be int!")

        # Store shape for accessing by indexing
        self._shape = shape

        # Check if the values are of valid type
        for i in values:
            if not isinstance(i, (int, float, bool)):
                raise ValueError("Array elements must be of type int, float or bool!")

        # Check if the number of values works with the shape
        if not prod(shape) == len(values):
            raise ValueError("Array must have matching shape and number of values!")

        # Assign values to a private instance attribute
        self._values = list(values)

        # Optional: If not all values are of same type, all are converted to floats.
        # Store type as attribute for access at runtime
        self.dtype = type(values[0])
        for i, val in enumerate(self._values):
            self._values[i] = self.dtype(val)


    def __getitem__(self, item):
        """ Returns the item at the provided index.
        
        Args:
            item (tuple)[int]: A tuple representing the index at which 

        Raises:
            IndexError: If a provided index is out of bound for that dimension.

        Returns:
            (int|float|bool|Array): The item(s) at the provided index.
        
        """
        if not isinstance(item, (list, tuple)):
            raise ValueError("Array index must be either list or tuple!")
    
        values = self._values.copy()
        for i, val in enumerate(item):
            if self._shape[i] <= val:
                raise IndexError(f"Array index out of range in dimension {i}")
            values = values[val::self._shape[i]]
        if len(values) == 1:
            return values[0]
        else:
            return Array(self._shape[len(item):], *values)

  
    def __str__(self):
        """Returns a nicely printable string representation of the array.

        Returns:
            str: A string representation of the array.

        """
        str_array = ""
        if len(self._shape) == 1:
            str_array += str(self._values)
        elif len(self._shape) == 2:
            for i in range(self._shape[1]):
                str_array += str(self._values[self._shape[0] * i:self._shape[0] * (i+1)]) + '\n'
            # Strip trailing 
            str_array = str_array.strip()
        else:
            str_array = NotImplemented
        return str_array


    def __add__(self, other):
        """Element-wise adds Array with another Array or number.

        If the method does not support the operation with the supplied arguments
        (specific data type or shape), it should return NotImplemented.

        Args:
            other (Array, float, int): The array or number to add element-wise to this array.

        Returns:
            Array: the sum as a new array.

        """
        
        # check that the method supports the given arguments (check for data type and shape of array)
        if isinstance(other, (int, float)):
            for i, val in enumerate(self._values):
                sum_array = self._values.copy()
                for i, val in enumerate(sum_array):
                    sum_array[i] += other
            return Array(self._shape, *sum_array)
        elif isinstance(other, Array):
            if self._shape == other._shape:
                sum_array = self._values.copy()
                for i, val in enumerate(sum_array):
                    sum_array[i] += other._values[i]
                return Array(self._shape, *sum_array)
            else:
                return NotImplemented
        else:
            return NotImplemented


    def __radd__(self, other):
        """Element-wise adds Array with another Array or number.

        If the method does not support the operation with the supplied arguments
        (specific data type or shape), it should return NotImplemented.

        Args:
            other (Array, float, int): The array or number to add element-wise to this array.

        Returns:
            Array: the sum as a new array.

        """
        return self.__add__(other)


    def __sub__(self, other):
        """Element-wise subtracts an Array or number from this Array.

        If the method does not support the operation with the supplied arguments
        (specific data type or shape), it should return NotImplemented.

        Args:
            other (Array, float, int): The array or number to subtract element-wise from this array.

        Returns:
            Array: the difference as a new array.

        """
        return self.__add__(-1 * other)


    def __rsub__(self, other):
        """Element-wise subtracts this Array from a number or Array.

        If the method does not support the operation with the supplied arguments
        (specific data type or shape), it should return NotImplemented.

        Args:
            other (Array, float, int): The array or number being subtracted from.

        Returns:
            Array: the difference as a new array.

        """
        return other + -1 * self


    def __mul__(self, other):
        """Element-wise multiplies this Array with a number or array.

        If the method does not support the operation with the supplied arguments
        (specific data type or shape), it should return NotImplemented.

        Args:
            other (Array, float, int): The array or number to multiply element-wise to this array.

        Returns:
            Array: a new array with every element multiplied with `other`.

        """
        if isinstance(other, (int, float)):
            for i, val in enumerate(self._values):
                sum_array = self._values.copy()
                for i, val in enumerate(sum_array):
                    sum_array[i] *= other
            return Array(self._shape, *sum_array)
        elif isinstance(other, Array):
            if self._shape == other._shape:
                sum_array = self._values.copy()
                for i, val in enumerate(sum_array):
                    sum_array[i] *= other._values[i]
                return Array(self._shape, *sum_array)
            else:
                return NotImplemented
        else:
            return NotImplemented


    def __rmul__(self, other):
        """Element-wise multiplies this Array with a number or array.

        If the method does not support the operation with the supplied arguments
        (specific data type or shape), it should return NotImplemented.

        Args:
            other (Array, float, int): The array or number to multiply element-wise to this array.

        Returns:
            Array: a new array with every element multiplied with `other`.

        """
        # Hint: this solution/logic applies for all r-methods
        return self.__mul__(other)

    def __eq__(self, other):
        """Compares an Array with another Array.

        If the two array shapes do not match, it should return False.
        If `other` is an unexpected type, return False.

        Args:
            other (Array): The array to compare with this array.

        Returns:
            bool: True if the two arrays are equal (identical). False otherwise.

        """
        if not isinstance(other, Array):
            return False
        elif self._shape != other._shape:
            return False
        else:
            return self._values == other._values


    def is_equal(self, other):
        """Compares an Array element-wise with another Array or number.

        If `other` is an array and the two array shapes do not match, this method should raise ValueError.
        If `other` is not an array or a number, it should return TypeError.

        Args:
            other (Array, float, int): The array or number to compare with this array.

        Returns:
            Array: An array of booleans with True where the two arrays match and False where they do not.
                   Or if `other` is a number, it returns True where the array is equal to the number and False
                   where it is not.

        Raises:
            ValueError: if the shape of self and other are not equal.

        """
        
        eq_values = []

        if isinstance(other, (int, float)):
            for i, val in self._values:
                eq_values[i] = val == other
        elif isinstance(other, Array):
            if self._shape != other._shape:
                raise ValueError
            for i, val in enumerate(other._values):
                eq_values.append(val == self._values[i])
        else:
            return TypeError
        return Array(self._shape, *eq_values)
    

    def min_element(self):
        """Returns the smallest value of the array.

        Only needs to work for type int and float (not boolean).

        Returns:
            float: The value of the smallest element in the array.

        """
        return min(self._values)

