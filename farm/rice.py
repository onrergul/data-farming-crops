"""This module defines the Rice class and its growth behavior."""


class Rice:
    """Represents a rice crop with a grain count."""

    def __init__(self):
        """Initialize a rice crop with zero grains."""
        self.grains = 0

    def water(self):
        """Increase the grain count by 5 when watered."""
        self.grains += 5

    def ripe(self):
        """Return True if the crop has at least 15 grains."""
        return self.grains >= 15

    def transplant(self):
        """Increase the grain count by 10 when transplanted."""
        self.grains += 10
