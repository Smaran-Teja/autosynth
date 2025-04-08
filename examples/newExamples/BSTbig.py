from autosynth import group, synth, synth_start, synthdepend, specifies

@synth()
class Book:
    def __init__(self, title: str, author: str, price: int):
        """
        Purpose: Initializes a Book with title, author, and price.

        >>> book = Book("1984", "George Orwell", 15)
        >>> book.title
        '1984'
        >>> book.author
        'George Orwell'
        >>> book.price
        15
        """
        self.title = title
        self.author = author
        self.price = price

    def __eq__(self, other):
        """
        Purpose: Checks if two books are the same based on title, author, and price.

        >>> Book("A", "B", 10) == Book("A", "B", 10)
        True
        >>> Book("A", "B", 10) == Book("X", "Y", 10)
        False
        """
        return (self.title == other.title and
                self.author == other.author and
                self.price == other.price)

    def __lt__(self, other):
        return (self.title, self.author, self.price) < (other.title, other.author, other.price)

    def __repr__(self):
        """
        Purpose: Returns a string representation of a book.

        >>> repr(Book("1984", "George Orwell", 15))
        "Book('1984', 'George Orwell', 15)"
        """
        return f"Book({self.title!r}, {self.author!r}, {self.price})"


# === Comparators ===
def by_title(b1: Book, b2: Book) -> int:
    """
    Compares books by title.

    >>> by_title(Book("A", "", 0), Book("B", "", 0))
    -1
    >>> by_title(Book("C", "", 0), Book("B", "", 0))
    1
    >>> by_title(Book("A", "", 0), Book("A", "", 0))
    0
    """
    return (b1.title > b2.title) - (b1.title < b2.title)


def by_author(b1: Book, b2: Book) -> int:
    """
    Compares books by author.

    >>> by_author(Book("", "Alice", 0), Book("", "Bob", 0))
    -1
    >>> by_author(Book("", "Charlie", 0), Book("", "Bob", 0))
    1
    >>> by_author(Book("", "Bob", 0), Book("", "Bob", 0))
    0
    """
    return (b1.author > b2.author) - (b1.author < b2.author)


def by_price(b1: Book, b2: Book) -> int:
    """
    Compares books by price.

    >>> by_price(Book("", "", 5), Book("", "", 10))
    -5
    >>> by_price(Book("", "", 20), Book("", "", 10))
    10
    >>> by_price(Book("", "", 15), Book("", "", 15))
    0
    """
    return b1.price - b2.price


# === List Implementation ===
class IList:
    def combine(self, other: 'IList') -> 'IList':
        raise NotImplementedError


class MtList(IList):
    def combine(self, other: 'IList') -> 'IList':
        """
        Purpose: Combining with an empty list returns the other list.

        >>> MtList().combine(MtList()).__class__.__name__
        'MtList'
        """
        return other


class ConsList(IList):
    def __init__(self, first: Book, rest: IList):
        self.first = first
        self.rest = rest

    def combine(self, other: 'IList') -> 'IList':
        """
        Purpose: Combines this list with another.

        >>> l1 = ConsList(Book("A", "", 1), MtList())
        >>> l2 = ConsList(Book("B", "", 2), MtList())
        >>> combined = l1.combine(l2)
        >>> isinstance(combined, ConsList)
        True
        """
        return ConsList(self.first, self.rest.combine(other))


# === Abstract BST ===
class ABST:
    def __init__(self, order):
        self.order = order

    def insert(self, data: Book):
        raise NotImplementedError

    def present(self, data: Book) -> bool:
        raise NotImplementedError

    def get_leftmost(self) -> Book:
        raise NotImplementedError

    def get_right(self) -> 'ABST':
        raise NotImplementedError

    def same_tree(self, other: 'ABST') -> bool:
        raise NotImplementedError

    def same_data(self, other: 'ABST') -> bool:
        raise NotImplementedError

    def is_leaf(self) -> bool:
        raise NotImplementedError

    def build_list(self) -> IList:
        raise NotImplementedError


class Leaf(ABST):
    def insert(self, item: Book):
        """
        Purpose: Insert into an empty tree creates a new Node.

        >>> isinstance(Leaf(by_title).insert(Book("A", "B", 1)), Node)
        True
        """
        return Node(self.order, item, Leaf(self.order), Leaf(self.order))

    def present(self, item: Book) -> bool:
        """
        Purpose: Nothing is present in a Leaf.

        >>> Leaf(by_title).present(Book("A", "B", 1))
        False
        """
        return False

    def get_leftmost(self) -> Book:
        raise Exception("No leftmost item of an empty tree")

    def get_right(self) -> 'ABST':
        raise Exception("No right of an empty tree")

    def same_tree(self, other: 'ABST') -> bool:
        return other.is_leaf()

    def same_data(self, other: 'ABST') -> bool:
        return True

    def is_leaf(self) -> bool:
        return True

    def build_list(self) -> IList:
        return MtList()


class Node(ABST):
    def __init__(self, order, data: Book, left: ABST, right: ABST):
        """
        Purpose: Initialize a Node with a comparator, a Book, and left/right subtrees.

        >>> node = Node(by_title, Book("B", "Author", 10), Leaf(by_title), Leaf(by_title))
        >>> node.data.title
        'B'
        >>> node.left.is_leaf()
        True
        """
        super().__init__(order)
        self.data = data
        self.left = left
        self.right = right

    def insert(self, item: Book):
        """
        Purpose: Insert a book into the tree, maintaining order.

        >>> tree = Leaf(by_price).insert(Book("A", "Author", 5)).insert(Book("B", "Author", 10))
        >>> tree.present(Book("A", "Author", 5))
        True
        >>> tree.present(Book("B", "Author", 10))
        True
        >>> tree.present(Book("C", "Author", 15))
        False
        """
        if self.order(item, self.data) < 0:
            return Node(self.order, self.data, self.left.insert(item), self.right)
        else:
            return Node(self.order, self.data, self.left, self.right.insert(item))

    def present(self, item: Book) -> bool:
        """
        Purpose: Check if a book is in the tree.

        >>> tree = Leaf(by_title).insert(Book("A", "X", 5)).insert(Book("B", "Y", 10))
        >>> tree.present(Book("A", "X", 5))
        True
        >>> tree.present(Book("C", "Z", 15))
        False
        """
        cmp = self.order(item, self.data)
        if cmp == 0:
            return True
        elif cmp < 0:
            return self.left.present(item)
        else:
            return self.right.present(item)

    def get_leftmost(self) -> Book:
        """
        Purpose: Get the leftmost (smallest) book in the tree.

        >>> tree = Leaf(by_price).insert(Book("C", "Author", 15)).insert(Book("A", "Author", 5))
        >>> tree.get_leftmost()
        Book('A', 'Author', 5)
        """
        if self.left.is_leaf():
            return self.data
        return self.left.get_leftmost()

    def get_right(self) -> ABST:
        """
        Purpose: Return the tree without the leftmost item.

        >>> tree = Leaf(by_price).insert(Book("A", "A", 5)).insert(Book("B", "B", 10))
        >>> isinstance(tree.get_right(), Node)
        True
        """
        if self.left.is_leaf():
            return self.right
        return Node(self.order, self.data, self.left.get_right(), self.right)

    def same_tree(self, other: 'ABST') -> bool:
        """
        Purpose: Check if two trees have the same structure and data.

        >>> t1 = Leaf(by_title).insert(Book("A", "X", 5))
        >>> t2 = Leaf(by_title).insert(Book("A", "X", 5))
        >>> t1.same_tree(t2)
        True
        """
        if not isinstance(other, Node):
            return False
        return (self.order(self.data, other.data) == 0 and
                self.left.same_tree(other.left) and
                self.right.same_tree(other.right))

    def same_data(self, other: 'ABST') -> bool:
        """
        Purpose: Check if this tree and another contain the same data.

        >>> t1 = Leaf(by_price).insert(Book("A", "X", 5))
        >>> t2 = Leaf(by_price).insert(Book("A", "X", 5))
        >>> t1.same_data(t2)
        True
        """
        return (other.present(self.data) and
                self.left.same_data(other) and
                self.right.same_data(other))

    def is_leaf(self) -> bool:
        """
        Purpose: Indicates that this is not a leaf.

        >>> Node(by_title, Book("A", "A", 1), Leaf(by_title), Leaf(by_title)).is_leaf()
        False
        """
        return False

    def build_list(self) -> IList:
        """
        Purpose: Build an in-order list from this tree.

        >>> tree = Leaf(by_title).insert(Book("B", "X", 10)).insert(Book("A", "Y", 5))
        >>> lst = tree.build_list()
        >>> isinstance(lst, ConsList)
        True
        """
        return self.left.build_list().combine(ConsList(self.data, self.right.build_list()))


synth_start()
