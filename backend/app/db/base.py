from app.db.session import Base

# Model imports removed to avoid circular dependencies
# Models should inherit from Base but don't need to be imported here
# They are registered when imported elsewhere

__all__ = [
    "Base",
]