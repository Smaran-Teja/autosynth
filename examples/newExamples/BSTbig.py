import unittest
from autosynth import synth, synth_start, synthdepend, specifies

# A functional binary search tree of books, ordered by a comparator.
# IList and ABST are hand-written interfaces; everything marked @synth is synthesized.
# Objects are synthesized in order and can only depend on objects defined before them, so Leaf (which
# creates Nodes) is told Node's constructor in its purpose statement, and tests that need both Leaf and
# Node are a unittest spec on Node.


@synth()
class Book:
    def __init__(self, title: str, author: str, price: int):
        """
        Purpose: Initializes a Book with title, author, and price.

        >>> book = Book("1984", "George Orwell", 15)
        >>> (book.title, book.author, book.price)
        ('1984', 'George Orwell', 15)
        """

    def __eq__(self, other):
        """
        Purpose: Two books are equal if their title, author and price are equal.

        >>> Book("A", "B", 10) == Book("A", "B", 10)
        True
        >>> Book("A", "B", 10) == Book("X", "Y", 10)
        False
        """

    def __repr__(self):
        """
        Purpose: Returns a string representation of a book.

        >>> repr(Book("1984", "George Orwell", 15))
        "Book('1984', 'George Orwell', 15)"
        """


# === Comparators: negative if b1 comes first, 0 if tied, positive if b2 comes first ===
@synth()
@synthdepend(Book)
def by_title(b1: Book, b2: Book) -> int:
    """
    Compares books by title, returning -1, 0 or 1.

    >>> by_title(Book("A", "", 0), Book("B", "", 0))
    -1
    >>> by_title(Book("C", "", 0), Book("B", "", 0))
    1
    >>> by_title(Book("A", "", 0), Book("A", "", 0))
    0
    """


@synth()
@synthdepend(Book)
def by_author(b1: Book, b2: Book) -> int:
    """
    Compares books by author, returning -1, 0 or 1.

    >>> by_author(Book("", "Alice", 0), Book("", "Bob", 0))
    -1
    >>> by_author(Book("", "Bob", 0), Book("", "Bob", 0))
    0
    """


@synth()
@synthdepend(Book)
def by_price(b1: Book, b2: Book) -> int:
    """
    Compares books by price, returning the difference in price.

    >>> by_price(Book("", "", 5), Book("", "", 10))
    -5
    >>> by_price(Book("", "", 15), Book("", "", 15))
    0
    """


# === Lists of books ===
class IList:
    '''An immutable list of books: MtList (empty) or ConsList (first, rest).'''

    def combine(self, other: 'IList') -> 'IList':
        '''Returns this list followed by other.'''
        raise NotImplementedError

    def to_list(self) -> list:
        '''Returns the elements as a Python list.'''
        raise NotImplementedError


@synth()
@synthdepend(IList)
class MtList(IList):
    def combine(self, other: IList) -> IList:
        """
        Purpose: Combining the empty list with another list returns the other list.

        >>> other = MtList()
        >>> MtList().combine(other) is other
        True
        """

    def to_list(self) -> list:
        """
        >>> MtList().to_list()
        []
        """


@synth()
@synthdepend(IList, MtList, Book)
class ConsList(IList):
    def __init__(self, first: Book, rest: IList):
        """
        Purpose: A non-empty list: first is the first element, rest is the rest of the list.
        """

    def combine(self, other: IList) -> IList:
        """
        Purpose: Returns a new list with this list's elements followed by other's.

        >>> l1 = ConsList(Book("A", "", 1), MtList())
        >>> l2 = ConsList(Book("B", "", 2), MtList())
        >>> l1.combine(l2).to_list() == [Book("A", "", 1), Book("B", "", 2)]
        True
        """

    def to_list(self) -> list:
        """
        >>> ConsList(1, ConsList(2, MtList())).to_list()
        [1, 2]
        """


# === Binary search trees ===
class ABST:
    '''
    A binary search tree of books ordered by the comparator `order`: Leaf (empty) or Node.
    Trees are immutable: insert and get_right return new trees.
    '''

    def __init__(self, order):
        self.order = order

    def insert(self, item: Book) -> 'ABST':
        '''Returns a new tree with item added; items that compare equal to a node's data go to its right.'''
        raise NotImplementedError

    def present(self, item: Book) -> bool:
        '''Whether some book in the tree compares equal (order(...) == 0) to item.'''
        raise NotImplementedError

    def get_leftmost(self) -> Book:
        '''The first book in order; raises Exception("No leftmost item of an empty tree") on a Leaf.'''
        raise NotImplementedError

    def get_right(self) -> 'ABST':
        '''The tree without its leftmost book; raises Exception("No right of an empty tree") on a Leaf.'''
        raise NotImplementedError

    def same_tree(self, other: 'ABST') -> bool:
        '''Whether other has the same shape with equal books in the same places.'''
        raise NotImplementedError

    def same_data(self, other: 'ABST') -> bool:
        '''Whether other contains equal books in the same order (its shape may differ).'''
        raise NotImplementedError

    def is_leaf(self) -> bool:
        raise NotImplementedError

    def build_list(self) -> IList:
        '''The books in order, as an IList.'''
        raise NotImplementedError


@synth()
@synthdepend(ABST, IList, MtList, ConsList, Book, by_title)
class Leaf(ABST):
    """An empty tree."""

    def insert(self, item: Book) -> ABST:
        """
        Purpose: Returns a Node holding item with two new empty Leaf subtrees, built as
        Node(order, data, left, right) using this leaf's order.
        """

    def present(self, item: Book) -> bool:
        """
        >>> Leaf(by_title).present(Book("X", "Author", 10))
        False
        """

    def get_leftmost(self) -> Book:
        """
        >>> Leaf(by_title).get_leftmost()
        Traceback (most recent call last):
            ...
        Exception: No leftmost item of an empty tree
        """

    def get_right(self) -> ABST:
        """
        >>> Leaf(by_title).get_right()
        Traceback (most recent call last):
            ...
        Exception: No right of an empty tree
        """

    def same_tree(self, other: ABST) -> bool:
        """
        Purpose: A leaf has the same shape as another tree only if that tree is a leaf.

        >>> Leaf(by_title).same_tree(Leaf(by_title))
        True
        """

    def same_data(self, other: ABST) -> bool:
        """
        Purpose: A leaf has the same data as another tree only if that tree has no books.

        >>> Leaf(by_title).same_data(Leaf(by_title))
        True
        """

    def is_leaf(self) -> bool:
        """
        >>> Leaf(by_title).is_leaf()
        True
        """

    def build_list(self) -> IList:
        """
        >>> isinstance(Leaf(by_title).build_list(), MtList)
        True
        """


@synth()
@synthdepend(ABST, IList, MtList, ConsList, Leaf, Book, by_title, by_price)
class Node(ABST):
    """A non-empty tree: a book (data) with left and right subtrees."""

    def __init__(self, order, data: Book, left: ABST, right: ABST):
        """
        >>> node = Node(by_title, Book("B", "Author", 10), Leaf(by_title), Leaf(by_title))
        >>> node.data.title, node.left.is_leaf()
        ('B', True)
        """

    def insert(self, item: Book) -> ABST:
        """
        >>> tree = Leaf(by_title).insert(Book("M", "", 1)).insert(Book("A", "", 2))
        >>> tree.left.data.title
        'A'
        """

    def present(self, item: Book) -> bool:
        """
        >>> tree = Leaf(by_price).insert(Book("A", "", 5)).insert(Book("B", "", 10))
        >>> tree.present(Book("Z", "", 10)), tree.present(Book("A", "", 7))
        (True, False)
        """

    def get_leftmost(self) -> Book: ...

    def get_right(self) -> ABST: ...

    def same_tree(self, other: ABST) -> bool: ...

    def same_data(self, other: ABST) -> bool: ...

    def is_leaf(self) -> bool:
        """
        >>> Node(by_title, Book("A", "", 1), Leaf(by_title), Leaf(by_title)).is_leaf()
        False
        """

    def build_list(self) -> IList: ...


@specifies("Node")
class TestBST(unittest.TestCase):
    def setUp(self):
        self.a, self.b, self.c, self.d = (Book(t, "Author", p) for t, p in (("A", 4), ("B", 2), ("C", 3), ("D", 1)))
        # B is the root: A on its left, C then D on its right
        self.tree = Leaf(by_title).insert(self.b).insert(self.a).insert(self.c).insert(self.d)
        # same books inserted in another order: a different shape
        self.other_shape = Leaf(by_title).insert(self.a).insert(self.b).insert(self.c).insert(self.d)

    def test_insert_from_leaf(self):
        node = Leaf(by_title).insert(self.a)
        self.assertIsInstance(node, Node)
        self.assertEqual(node.data, self.a)
        self.assertTrue(node.left.is_leaf() and node.right.is_leaf())

    def test_build_list_is_in_order(self):
        self.assertEqual(self.tree.build_list().to_list(), [self.a, self.b, self.c, self.d])
        by_price_tree = Leaf(by_price).insert(self.a).insert(self.b).insert(self.c).insert(self.d)
        self.assertEqual(by_price_tree.build_list().to_list(), [self.d, self.b, self.c, self.a])

    def test_get_leftmost_and_right(self):
        self.assertEqual(self.tree.get_leftmost(), self.a)
        rest = self.tree.get_right()
        self.assertEqual(rest.build_list().to_list(), [self.b, self.c, self.d])
        self.assertEqual(rest.get_leftmost(), self.b)
        self.assertEqual(self.tree.build_list().to_list(), [self.a, self.b, self.c, self.d])  # unchanged

    def test_same_tree_and_same_data(self):
        copy = Leaf(by_title).insert(self.b).insert(self.a).insert(self.c).insert(self.d)
        self.assertTrue(self.tree.same_tree(copy))
        self.assertFalse(self.tree.same_tree(self.other_shape))
        self.assertTrue(self.tree.same_data(self.other_shape))
        self.assertFalse(self.tree.same_data(self.tree.get_right()))
        self.assertFalse(self.tree.same_tree(Leaf(by_title)))
        self.assertFalse(Leaf(by_title).same_tree(self.tree))
        self.assertFalse(Leaf(by_title).same_data(self.tree))

    def test_present(self):
        self.assertTrue(self.tree.present(Book("C", "Someone else", 99)))  # by_title only compares titles
        self.assertFalse(self.tree.present(Book("E", "Author", 1)))


synth_start()

if __name__ == "__main__":
    tree = Leaf(by_title).insert(Book("Dune", "Herbert", 10)).insert(Book("Beloved", "Morrison", 12))
    print(tree.build_list().to_list())
