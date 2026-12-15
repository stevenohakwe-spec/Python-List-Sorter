# Python List Sorter

## Project Overview

This project is a Python-based command-line application designed to generate, organize, and sort numerical data using a manually implemented sorting algorithm.

The program allows users to either create a customized list of integers or randomly generate a list. The application then processes the data using a selection-based sorting algorithm and displays the elements in ascending order.

This project was developed as an independent programming exercise to strengthen Python proficiency, algorithm development, and data structure manipulation.

## Features

- Interactive command-line menu.
- Manual numerical list creation.
- Randomized numerical list generation.
- Custom sorting algorithm implemented from scratch.
- Support for duplicate and negative numerical values.
- Preservation of the original unordered list.
- Separate display of unordered and ordered data.
- Modular, function-based program structure.

## How It Works

The program operates in four stages:

1. **Mode Selection:** The user chooses between manual list creation and random list generation.
2. **List Generation:** The program initializes the original list, an output list, and a Boolean availability list.
3. **Sorting:** The algorithm repeatedly identifies the smallest available number, transfers it into the output list, and marks its original position as unavailable.
4. **Output:** The sorted list is displayed in ascending numerical order.

## Sorting Algorithm

The program implements a variation of selection sort without relying on Python's built-in sorting functions.

Three lists are utilized:

- `number_list`: Stores the original numerical data.
- `number_listF`: Stores the sorted numerical data.
- `available_number`: Tracks which elements remain available for selection.

During each iteration, the algorithm searches for the smallest available element and places it into the next position of the sorted list.

### Computational Complexity

| Metric | Complexity |
|---|---|
| Best-case time complexity | O(n²) |
| Average-case time complexity | O(n²) |
| Worst-case time complexity | O(n²) |
| Auxiliary space complexity | O(n) |

Unlike conventional in-place selection sort, this implementation utilizes additional lists to preserve the original data.

## Example

**Unordered List**

```python
[42, 17, 63, 25, 17]
```

**Ordered List**

```python
[17, 17, 25, 42, 63]
```

## Random List Generation

When random generation is selected, the program generates:

- A list containing between 5 and 15 elements.
- Integer values ranging from 15 to 75.

Manual list creation allows users to specify their own list size and integer values.

## Programming Concepts Demonstrated

- Python lists and indexing
- Sorting algorithm development
- Computational complexity
- Boolean state tracking
- Random number generation
- Functions and multiple return values
- Tuple unpacking
- Nested loops
- Conditional statements
- Dynamic data processing
- Command-line user interaction

## Requirements

- Python 3
- Python standard libraries:
  - `random`
  - `math`
  - `time`

No external dependencies are required.

## Running the Program

Download the Python source file and execute the following command in a terminal:

```bash
python "main (1).py"
```

Select the desired list generation method and follow the on-screen instructions.

## Current Limitations

- Quadratic time complexity limits efficiency for large datasets.
- Additional memory is required for the sorted list and Boolean availability list.
- Input validation is limited.
- Sorting is restricted to ascending order.
- The application currently accepts integer values only.

## Potential Future Improvements

- Implement additional sorting algorithms.
- Introduce ascending and descending sorting options.
- Compare algorithm execution times.
- Reduce auxiliary memory requirements.
- Implement comprehensive input validation.
- Support floating-point numerical values.
- Introduce algorithm performance benchmarking and visualization.

## Project Objective

The primary objective of this project is to develop practical Python programming skills while strengthening knowledge of sorting algorithms, computational complexity, data structures, and modular software development.
