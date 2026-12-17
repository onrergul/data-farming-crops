"""This module defines the Rice class and its growth behavior."""

from farm.crop import Crop


class Rice(Crop):
    """Represents a rice crop that inherits from Crop."""

    def water(self):
        """Increase the grain count by 5 when watered."""
        self.grains += 5

    def transplant(self):
        """Increase the grain count by 10 when transplanted."""
        self.grains += 10
