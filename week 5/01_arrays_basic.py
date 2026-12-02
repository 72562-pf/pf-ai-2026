import numpy as np

# 1. Five-element marks vector
marks = np.array([78, 85, 91, 66, 88])

# 2. 3 x 4 matrix containing 0 to 11
matrix_3x4 = np.arange(12).reshape(3, 4)

# 3. Two 4 x 4 grayscale images filled with zeros
# (Using 3D array shape (2, 4, 4) for uint8 grayscale image values)
grayscale_images = np.zeros((2, 4, 4), dtype=np.uint8)

# 4. 4 x 4 identity matrix
identity_4x4 = np.eye(4)

# 5. Ten evenly spaced values from 0 to 1
evenly_spaced = np.linspace(0, 1, 10)



# Array definitions
marks = np.array([78, 85, 91, 66, 88])
matrix_3x4 = np.arange(12).reshape(3, 4)
grayscale_images = np.zeros((2, 4, 4), dtype=np.uint8)
identity_4x4 = np.eye(4)
evenly_spaced = np.linspace(0, 1, 10)

# Test 1: Confirm matrix size
assert matrix_3x4.size == 12  # True (3 rows * 4 columns = 12 total elements)

# Test 2: Confirm images dimensions
assert grayscale_images.ndim == 3  # True (3 dimensions: image_count x height x width)
assert grayscale_images.shape == (2, 4, 4)  # True (2 images, each 4x4 pixels)