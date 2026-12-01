"""Created a random 5x5 array and replace its maximum value with zero."""

import numpy as np


def main():
    rng = np.random.default_rng()
    array = rng.random((5, 5))
    print("Original array:")
    print(array)

    # argmax finds the maximum's flat index; unravel_index gives (row, column).
    max_index = np.unravel_index(np.argmax(array), array.shape)
    print(f"\nMaximum value: {array[max_index]:.6f}")
    array[max_index] = 0

    print("\nArray after replacing the maximum with 0:")
    print(array)


if __name__ == "__main__":
    main()
