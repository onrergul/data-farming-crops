# pylint: disable=too-few-public-methods

"""This module defines the base class for crops."""


class Crop:
    """Represents a crop with shared growth characteristics."""

    def __init__(self):
        """Initialize a crop with zero grains."""
        self.grains = 0

    def ripe(self):
        """Return True if the crop has at least 15 grains."""
        return self.grains >= 15
