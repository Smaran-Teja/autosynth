from autosynth import group, synth, synth_start, synthdepend, specifies


@synth()

class Book:
    def __init__(self, title, price):
        """
        Purpose: Initializes a Book with a title and a price.

        >>> book = Book("Harry Potter", 20)
        >>> book.title
        'Harry Potter'
        >>> book.price
        20
        """
        pass

    def __repr__(self):
        """
        Purpose: Returns a string representation of the book.

        >>> book = Book("Harry Potter", 20)
        >>> repr(book)
        'Harry Potter ($20)'
        """
        pass

    def __eq__(self, other):
        """
        Purpose: Checks equality between two Book objects.

        >>> book1 = Book("Harry Potter", 20)
        >>> book2 = Book("Harry Potter", 20)
        >>> book1 == book2
        True
        >>> book3 = Book("Alchemist", 10)
        >>> book1 == book3
        False
        """
        pass


# === Comparators ===
@synth()
@synthdepend(Book)
def by_title(b1, b2):
    """
    Purpose: Compares two books by their titles lexicographically.

    >>> by_title(Book("A", 10), Book("B", 10))
    -1
    >>> by_title(Book("B", 10), Book("A", 10))
    1
    >>> by_title(Book("A", 10), Book("A", 10))
    0
    """
    pass

@synth()
@synthdepend(Book)
def by_price(b1, b2):
    """
    Purpose: Compares two books by their price numerically.

    >>> by_price(Book("A", 5), Book("B", 10))
    -1
    >>> by_price(Book("B", 20), Book("A", 10))
    1
    >>> by_price(Book("C", 15), Book("C", 15))
    0
    """
    pass


# === Abstract BST ===
@synth()
class ABST:
    def __init__(self, order):
        """
        Purpose: Initializes the BST with a comparator function.
        """
        pass

    def insert(self, item):
        """Insert an item into the tree."""
        pass

    def present(self, item):
        """Check if an item is present in the tree."""
        pass

    def print_in_order(self):
        """Print all elements in the tree in sorted order."""
        pass


# === Leaf ===
@synth()
@synthdepend(ABST, Book, by_title)
class Leaf(ABST):
    def insert(self, item):
        """
        Purpose: Insert into a leaf creates a new Node holding the item, built as
        Node(order, data, left, right) with two new empty Leaf subtrees.

        >>> leaf = Leaf(by_title)
        >>> new_tree = leaf.insert(Book("A", 10))
        >>> isinstance(new_tree, Node)
        True
        """
        pass

    def present(self, item):
        """
        Purpose: Nothing is ever present in a Leaf.

        >>> Leaf(by_title).present(Book("A", 10))
        False
        """
        pass

    def print_in_order(self):
        """
        Purpose: Leaf prints nothing.

        >>> Leaf(by_title).print_in_order()  # No output expected
        """
        pass


# === Node ===
@synth()
@synthdepend(ABST, Leaf, Book, by_title, by_price)
class Node(ABST):
    def __init__(self, order, data, left, right):
        """
        Purpose: Initialize a Node with data and left/right subtrees.

        >>> node = Node(by_title, Book("B", 10), Leaf(by_title), Leaf(by_title))
        >>> node.data.title
        'B'
        """
        pass

    def insert(self, item):
        """
        Purpose: Insert an item into the correct position based on comparator.

        >>> tree = Leaf(by_price).insert(Book("A", 5)).insert(Book("B", 10))
        >>> tree.present(Book("A", 5))
        True
        >>> tree.present(Book("B", 10))
        True
        """
        pass

    def present(self, item):
        """
        Purpose: Check if an item exists in the BST.

        >>> tree = Leaf(by_title).insert(Book("A", 5)).insert(Book("B", 10))
        >>> tree.present(Book("A", 5))
        True
        >>> tree.present(Book("C", 15))
        False
        """
        pass

    def print_in_order(self):
        """
        Purpose: Print all elements of the BST in order.

        >>> tree = Leaf(by_title).insert(Book("B", 5)).insert(Book("A", 4))
        >>> tree.print_in_order()  # Should print A first, then B
        A ($4)
        B ($5)
        """
        pass


synth_start()
