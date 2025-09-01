from lib.book import Book
import pytest

def test_book_has_title():
    book = Book("1984", 328)
    assert book.title == "1984"

def test_book_page_count_must_be_int():
    with pytest.raises(TypeError):
        Book("1984", "three hundred")
