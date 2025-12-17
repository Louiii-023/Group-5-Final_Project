class InventoryError(Exception):
    """Base class for exceptions in this application."""
    pass

class StockError(InventoryError):
    """Exception raised for errors in the stock (e.g., not enough stock)."""
    pass

class DatabaseError(InventoryError):
    """Exception raised for database related errors."""
    pass
