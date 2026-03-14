
from enum import Enum


class Area(str, Enum):

    BATHROOM = "Bathroom"
    BEDROOM = "Bedroom"
    BALCONY = "Balcony"
    TERRACE = "Terrace"
    EXTERNAL_WALL = "External Wall"
    HALL = "Hall"
    PASSAGE = "Passage"
    STAIRCASE = "Staircase"
    UNKNOWN = "Unknown"