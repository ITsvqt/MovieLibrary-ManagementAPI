from enum import StrEnum


class UserRole(StrEnum):
    ADMIN = "ADMIN"
    USER = "USER"
    
class SortOrder(StrEnum):
    ASCENDING = "asc"
    DESCENDING = "desc"