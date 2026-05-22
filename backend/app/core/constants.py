from enum import Enum


class UserRole(str, Enum):
    ADMIN = "ADMIN"
    MANAGER = "MANAGER"


class SegmentLevel(str, Enum):
    PLATINUM = "Platinum"
    GOLD = "Gold"
    SILVER = "Silver"


SEGMENT_ORDER = [SegmentLevel.PLATINUM, SegmentLevel.GOLD, SegmentLevel.SILVER]
