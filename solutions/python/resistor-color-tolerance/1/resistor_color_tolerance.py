"""Module to implement a resistor color band decoder with tolerance."""

# The position of each color in this list is its numerical value (black = 0 ... white = 9).
# The same value is used for digits and for the multiplier exponent.
COLORS = ["black", "brown", "red",
          "orange", "yellow", "green",
          "blue", "violet", "grey",
          "white"]

# Tolerance percentage for each color allowed on the last band.
TOLERANCE = {"grey": 0.05, "violet": 0.1, "blue": 0.25,
             "green": 0.5, "brown": 1, "red": 2,
             "gold": 5, "silver": 10}

# Metric prefixes ordered from largest to smallest, so the first
# divisor that fits the value is always the best unit to display.
UNITS = [(1_000_000_000, "gigaohms"), (1_000_000, "megaohms"), (1_000, "kiloohms"),
         (1, "ohms")]


def label_decoder(colors):
    """Main function to return the full resistor label including tolerance."""
    # A single band is always black and carries no tolerance.
    if len(colors) == 1:
        return "0 ohms"
    # The last band is always the tolerance.
    return f"{get_resistor_label(colors)} ±{tolerance_percentage(colors[-1])}%"


def color_value(colors):
    """Extract and combine the significant digits from the initial color bands."""
    result = 0
    # Skip the last two bands: multiplier and tolerance.
    # The remaining bands (2 or 3) are the significant digits.
    for band_index in range(len(colors) - 2):
        # Shift the current result left by one decimal place and append the new digit.
        result = result * 10 + color_code(colors[band_index])
    return result


def color_code(color):
    """Return the numerical index for a specific color band."""
    return COLORS.index(color)


def tolerance_percentage(color):
    """Retrieve the tolerance percentage value from the tolerance band."""
    return TOLERANCE[color]


def get_resistor_label(colors):
    """Calculate the total resistance and format it with the appropriate metric prefix."""
    # The second to last band is the multiplier, used as a power of ten.
    full_value_int = color_value(colors) * (10 ** color_code(colors[-2]))

    for divisor, unit_name in UNITS:
        if full_value_int >= divisor:
            final_value = full_value_int / divisor
            # Show whole numbers without the decimal part (e.g. 33 instead of 33.0).
            if final_value == int(final_value):
                final_value = int(final_value)
            return f"{final_value} {unit_name}"

    # Reached only when the total value is 0 (e.g. black, black, black, red):
    # no divisor fits, so fall back to zero ohms.
    return "0 ohms"