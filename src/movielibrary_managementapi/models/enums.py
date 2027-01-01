from enum import StrEnum, IntEnum


class UserRole(StrEnum):
    ADMIN = "ADMIN"
    USER = "USER"
    
class EnrichmentStatus(IntEnum):
    PENDING = 1
    COMPLETED = 2
    NOT_FOUND = 3
    FAILED = 4
    
class SortOrder(StrEnum):
    ASCENDING = "asc"
    DESCENDING = "desc"