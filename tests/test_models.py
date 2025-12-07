import sys
sys.path.insert(0, '..')

from models.product import Product
from models.user import User


def test_product_creation():
    """Test that a Product can be created with correct attributes."""
    product = Product(id=1, name="Laptop", price=999.99)
    
    assert product.id == 1, "Product ID should be 1"
    assert product.name == "Laptop", "Product name should be 'Laptop'"
    assert product.price == 999.99, "Product price should be 999.99"
    
    print("✓ test_product_creation passed!")


def test_user_creation():
    """Test that a User can be created with correct attributes."""
    user = User(id=1, name="John Doe", email="john@example.com")
    
    assert user.id == 1, "User ID should be 1"
    assert user.name == "John Doe", "User name should be 'John Doe'"
    assert user.email == "john@example.com", "User email should be 'john@example.com'"
    
    print("✓ test_user_creation passed!")


if __name__ == "__main__":
    print("Running tests...\n")
    
    test_product_creation()
    test_user_creation()
    
    print("\nAll tests passed!")

