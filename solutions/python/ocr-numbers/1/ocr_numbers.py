"""Module to implement OCR conversion of digit grids into text."""

# Maps each 3x4 cell, represented as a tuple of four 3-character lines,
# to the digit it draws. Tuples are used because they are hashable
# and can therefore be dictionary keys.
DIGITS_PATTERN = {
    (" _ ", "| |", "|_|", "   "): "0",
    ("   ", "  |", "  |", "   "): "1",
    (" _ ", " _|", "|_ ", "   "): "2",
    (" _ ", " _|", " _|", "   "): "3",
    ("   ", "|_|", "  |", "   "): "4",
    (" _ ", "|_ ", " _|", "   "): "5",
    (" _ ", "|_ ", "|_|", "   "): "6",
    (" _ ", "  |", "  |", "   "): "7",
    (" _ ", "|_|", "|_|", "   "): "8",
    (" _ ", "|_|", " _|", "   "): "9"
}


def validate_input(input_grid):
    # Every group of cells is 4 lines high, so the line count must be a multiple of four.
    if len(input_grid) % 4 != 0:
        raise ValueError("Number of input lines is not a multiple of four")
    # Every cell is 3 columns wide, so each line length must be a multiple of three.
    for row in input_grid:
        if len(row) % 3 != 0:
            raise ValueError("Number of input columns is not a multiple of three")


def extract_number(input_grid, row, col):
    # Cut out the 3x4 cell whose top-left corner is at (row, col):
    # take the same 3 columns from each of the 4 consecutive lines.
    number = []
    for offset in range(4):
        cell_line = input_grid[row + offset][col:col + 3]
        number.append(cell_line)
    return number


def translate_number(number):
    # Unknown patterns are not an error: they become "?".
    return DIGITS_PATTERN.get(tuple(number), "?")


def convert(input_grid):
    # Validate the size first, so the parsing below can assume a well-formed grid.
    validate_input(input_grid)
    result = ""

    # Each iteration handles one line of cells (4 grid rows).
    for row in range(0, len(input_grid), 4):
        # Walk the line 3 columns at a time, one cell per step.
        for col in range(0, len(input_grid[row]), 3):
            number = extract_number(input_grid, row, col)
            result += translate_number(number)
        # Separate lines of cells with a comma, but not after the last one.
        if row + 4 < len(input_grid):
            result += ","
    return result