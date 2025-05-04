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
        Inserts a Book into an empty (leaf) node.

        >>> t = leaf_insert(by_title, Book("A", "Author", 10))
        >>> isinstance(t, Node)
        True
        >>> t.data == Book("A", "Author", 10)
        True
        """
        return Node(order, item, Leaf(order), Leaf(order))

    def present(self, item: Book) -> bool:
        """
        Always returns False since a Leaf is an empty tree.

        >>> leaf_present(Book("X", "Author", 10))
        False
        """
        return False

    def get_leftmost(self) -> Book:
        """
        Raises an exception since a leaf has no leftmost item.

        >>> leaf_get_leftmost()
        Traceback (most recent call last):
            ...
        Exception: No leftmost item of an empty tree
        """
        raise Exception("No leftmost item of an empty tree")

    def get_right(self) -> 'ABST':
        """
        Raises an exception since a leaf has no right subtree.

        >>> leaf_get_right()
        Traceback (most recent call last):
            ...
        Exception: No right of an empty tree
        """
        raise Exception("No right of an empty tree")

    def same_tree(self, other: 'ABST') -> bool:
        """
        A leaf is only structurally identical to another leaf.

        >>> leaf_same_tree(Leaf(by_title))
        True
        >>> leaf_same_tree(Node(by_title, Book("A", "B", 1), Leaf(by_title), Leaf(by_title)))
        False
        """
        return other.is_leaf()

    def same_data(self, other: 'ABST') -> bool:
        """
        A leaf has no data, so it always returns True for same_data.
        """
        return True

    def is_leaf(self) -> bool:
        """
        A Leaf is always a leaf.

        >>> leaf_is_leaf()
        True
        """
        return True

    def build_list(self) -> IList:
        """
        A leaf builds an empty list.

        >>> isinstance(leaf_build_list(), MtList)
        True
        """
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
        Inserts a Book into a non-empty (node) BST.

        >>> left = Leaf(by_title)
        >>> right = Leaf(by_title)
        >>> root = Node(by_title, Book("M", "Author", 10), left, right)
        >>> new_tree = node_insert(by_title, root, Book("A", "Author", 5))
        >>> new_tree.left.present(Book("A", "Author", 5))
        True
        """
        if order(item, self.data) < 0:
            return Node(order, self.data, self.left.insert(item), self.right)
        else:
            return Node(order, self.data, self.left, self.right.insert(item))

    def present(self, item: Book) -> bool:
        """
        Checks if a Book is present in a non-empty (node) BST.

        >>> n = Node(by_title, Book("B", "A", 5), Leaf(by_title), Leaf(by_title))
        >>> node_present(by_title, n, Book("B", "A", 5))
        True
        >>> node_present(by_title, n, Book("Z", "A", 5))
        False
        """
        cmp = order(item, self.data)
        if cmp == 0:
            return True
        elif cmp < 0:
            return self.left.present(item)
        else:
            return self.right.present(item)

    def get_leftmost(self) -> Book:
        """
        Gets the leftmost Book in the tree.

        >>> left = Node(by_price, Book("A", "X", 5), Leaf(by_price), Leaf(by_price))
        >>> root = Node(by_price, Book("B", "Y", 10), left, Leaf(by_price))
        >>> node_get_leftmost(root)
        Book('A', 'X', 5)
        """
        if self.left.is_leaf():
            return self.data
        return self.left.get_leftmost()

    def get_right(self) -> ABST:
        """
        Returns the BST with the leftmost node removed.

        >>> left = Node(by_title, Book("A", "Author", 5), Leaf(by_title), Leaf(by_title))
        >>> root = Node(by_title, Book("B", "Author", 10), left, Leaf(by_title))
        >>> right_subtree = node_get_right(root)
        >>> right_subtree.left.is_leaf()
        True
        """
        if self.left.is_leaf():
            return self.right
        return Node(self.order, self.data, self.left.get_right(), self.right)

    def same_tree(self, other: 'ABST') -> bool:
        """
        Checks if two nodes are structurally identical and have the same data.

        >>> n1 = make_node(by_title, Book("A", "B", 1), make_leaf(by_title), make_leaf(by_title))
        >>> n2 = make_node(by_title, Book("A", "B", 1), make_leaf(by_title), make_leaf(by_title))
        >>> node_same_tree(by_title, n1, n2)
        True
        """
        if not isinstance(other, Node):
            return False
        return (self.data == other.data and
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
        A Node is never a leaf.

        >>> node_is_leaf()
        False
        """
        return False

    def build_list(self) -> IList:
        """
        Builds an in-order list of all books in the BST.

        >>> n = node_insert(by_price, node_insert(by_price, make_leaf(by_price), Book("A", "B", 5)), Book("C", "D", 10))
        >>> lst = node_build_list(n)
        >>> isinstance(lst, ConsList)
        True
        """
        return self.left.build_list().combine(ConsList(self.data, self.right.build_list()))


synth_start()
