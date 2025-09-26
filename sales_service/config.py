import os

DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://testuser:testpass@localhost:5432/marketplace"
    )