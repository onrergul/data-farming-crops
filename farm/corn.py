"""This module defines the Corn class and its growth behavior."""


class Corn:
    """Represents a corn crop with a grain count."""

    def __init__(self):
        """Initialize a corn crop with zero grains."""
        self.grains = 0

    def water(self):
        """Increase the grain count by 10 each time the crop is watered."""
        self.grains += 10

    def ripe(self):
        """Return True if the crop has at least 15 grains."""
        return self.grains >= 15
