from enum import Enum

class Role(str, Enum):
    ADMIN = "admin" # Superuser
    REGISTRAR = "registrar" # Interface A
    VOTER = "voter" # Interface B
    COMMISSIONER = "commissioner" # Interface C
