from lib.shoe import Shoe
import pytest

def test_shoe_has_brand():
    shoe = Shoe("Nike", 42)
    assert shoe.brand == "Nike"

def test_shoe_size_must_be_number():
    with pytest.raises(TypeError):
        Shoe("Adidas", "forty two")
