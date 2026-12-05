# C++ Matrix-Based Text Encoder

[![C++ CI](https://github.com/cavusogluercument/cpp-matrix-text-encoder/actions/workflows/ci.yml/badge.svg)](https://github.com/cavusogluercument/cpp-matrix-text-encoder/actions/workflows/ci.yml)
![C++](https://img.shields.io/badge/C%2B%2B-17-00599C)
![Build](https://img.shields.io/badge/Build-GNU%20Make-orange)
![License](https://img.shields.io/badge/License-MIT-green)
![Algorithm](https://img.shields.io/badge/Algorithm-Matrix-blue)
![Interface](https://img.shields.io/badge/Interface-CLI-purple)

## Overview

A lightweight matrix-based text encoding application developed
in C++17, designed to transform file-based text into a
two-dimensional matrix using square-root-based dimension
calculation.

The project demonstrates algorithm design, mathematical
operations, dynamic memory management, string manipulation,
and file processing in C++.

## Project Objectives

- Read text from an external input file.
- Remove whitespace from the input text.
- Calculate the processed text length.
- Determine optimal matrix dimensions.
- Transform linear text into a two-dimensional matrix.
- Prevent character loss during matrix generation.
- Demonstrate efficient memory management.
- Support automated compilation and functional testing.

## Key Features

- File-based text processing
- Whitespace removal
- Dynamic matrix generation
- Square-root-based dimension calculation
- Row-major text arrangement
- Matrix capacity validation
- Input validation and error handling
- English command-line interface
- GNU Make build automation
- Visual Studio Code integration

## Algorithm Workflow

1. Open the input text file.
2. Read the file contents.
3. Remove whitespace characters.
4. Calculate the processed text length.
5. Calculate the floor and ceiling of its square root.
6. Determine suitable matrix dimensions.
7. Validate that the matrix capacity is sufficient.
8. Populate the matrix in row-major order.
9. Display the resulting matrix.

## Mathematical Model

Let L represent the length of the processed text.

The matrix dimensions are determined according to:

- floor(sqrt(L)) <= rows <= columns <= ceil(sqrt(L))
- rows * columns >= L

If the initial matrix capacity is insufficient, the number
of rows is increased to prevent character loss.

## Example

Input text:

```text
Hello World
```

Processed text:

```text
HelloWorld
```

Text length:

```text
L = 10
Rows = 3
Columns = 4
```

Generated matrix:

```text
Hell
oWor
ld
```

Unused matrix cells are padded with spaces.

## Technologies Used

- C++17
- Standard Template Library (STL)
- Mathematical algorithms
- Matrix-based data representation
- String manipulation
- File handling
- GNU Make
- Visual Studio Code
- GCC / MinGW

## C++ Libraries

| Library | Purpose |
|---|---|
| iostream | Console input and output |
| fstream | File input operations |
| string | Text storage and manipulation |
| cmath | Mathematical calculations |
| vector | Dynamic matrix storage |
| cctype | Whitespace detection |

## Project Structure

```text
cpp-matrix-text-encoder/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .vscode/
│   ├── tasks.json
│   └── launch.json
├── src/
│   └── text_encoder.cpp
├── examples/
│   └── input.txt
├── tests/
│   └── test_encoder.py
├── .gitignore
├── LICENSE
├── Makefile
└── README.md
```

## Build and Run

### Using Makefile

Build the application:

```bash
make
```

Build and run:

```bash
make run
```

Clean generated files:

```bash
make clean
```

Windows users with MinGW can use `mingw32-make`
instead of `make`.

### Manual Compilation

```bash
g++ -std=c++17 -Wall -Wextra src/text_encoder.cpp -o text_encoder
```

### Execution

Windows:

```bash
.\text_encoder.exe examples/input.txt
```

Linux / macOS:

```bash
./text_encoder examples/input.txt
```

## Testing

The planned testing framework covers:

- Whitespace removal
- Matrix dimension calculation
- Matrix capacity validation
- Character preservation
- Empty input handling
- Missing file handling
- Multiline text processing
- Large input processing

## Requirements

- C++17-compatible compiler
- GCC, MinGW, or Clang
- GNU Make (optional)
- Python 3 (for automated testing)
- Visual Studio Code (optional)
- GDB (optional)

## Security Notice

This project implements matrix-based text transformation
for educational purposes.

It is not a cryptographically secure encryption algorithm
and should not be used to protect sensitive information.

## Future Improvements

- Column-based text encoding
- Matrix-based decoding
- Configurable matrix dimensions
- UTF-8 character support
- Output file generation
- Graphical user interface
- Advanced encoding algorithms
- Performance benchmarking

## License

This project is licensed under the MIT License.

See the LICENSE file for details.

## Author

**Ercüment Çavuşoğlu**

[GitHub Profile](https://github.com/cavusogluercument)
