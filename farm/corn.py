"""This module defines the Corn class and its growth behavior."""

from farm.crop import Crop


class Corn(Crop):
    """Represents a corn crop that inherits from Crop."""

    def water(self):
        """Increase the grain count by 10 when watered."""
        self.grains += 10
