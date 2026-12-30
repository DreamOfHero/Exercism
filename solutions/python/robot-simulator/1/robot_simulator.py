"""Module to implement a robot simulator on an infinite grid."""

# Directions are numbered clockwise, so a right turn is +1 and a left turn is -1.
NORTH = 0
EAST = 1
SOUTH = 2
WEST = 3

# (x, y) displacement for one step, indexed by direction.
# The order must match the direction constants above.
MOVEMENTS = [
    (0, 1),   # NORTH
    (1, 0),   # EAST
    (0, -1),  # SOUTH
    (-1, 0)   # WEST
]


class Robot:
    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.direction = direction
        self.x = x_pos
        self.y = y_pos

    @property
    def coordinates(self):
        # Expose the position as a read-only (x, y) tuple.
        return (self.x, self.y)

    def move(self, instructions):
        # Execute the instructions one character at a time.
        # "A" advances, anything else is handled by rotate().
        for instruction in instructions:
            if instruction == "A":
                self.advance()
            else:
                self.rotate(instruction)

    def rotate(self, rotation_to):
        # Unknown instructions are ignored.
        if rotation_to not in ("R", "L"):
            return
        rotate_direction = 1
        if rotation_to == "L":
            rotate_direction = -1
        # Modulo wraps around: turning left from NORTH (0) gives -1 % 4 = 3, which is WEST.
        self.direction = (self.direction + rotate_direction) % len(MOVEMENTS)

    def advance(self):
        # Move one step in the direction the robot is facing.
        x_move, y_move = MOVEMENTS[self.direction]
        self.x += x_move
        self.y += y_move