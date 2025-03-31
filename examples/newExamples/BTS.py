from synth.lib.synth import synth, synth_start
from synth.lib.synthdepend import synthdepend


@synth()
# === Book class ===
class Book:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def __repr__(self):
        return f"{self.title} (${self.price})"

    def __eq__(self, other):
        return isinstance(other, Book) and self.title == other.title and self.price == other.price


# === Comparators ===
def by_title(b1, b2):
    return (b1.title > b2.title) - (b1.title < b2.title)

def by_price(b1, b2):
    return (b1.price > b2.price) - (b1.price < b2.price)


# === Abstract BST ===
class ABST:
    def __init__(self, order):
        self.order = order

    def insert(self, item):
        raise NotImplementedError

    def present(self, item):
        raise NotImplementedError

    def print_in_order(self):
        raise NotImplementedError


# === Leaf ===
class Leaf(ABST):
    def insert(self, item):
        return Node(self.order, item, Leaf(self.order), Leaf(self.order))

    def present(self, item):
        return False

    def print_in_order(self):
        pass


# === Node ===
class Node(ABST):
    def __init__(self, order, data, left, right):
        super().__init__(order)
        self.data = data
        self.left = left
        self.right = right

    def insert(self, item):
        if self.order(item, self.data) < 0:
            return Node(self.order, self.data, self.left.insert(item), self.right)
        else:
            return Node(self.order, self.data, self.left, self.right.insert(item))

    def present(self, item):
        cmp = self.order(item, self.data)
        if cmp == 0:
            return True
        elif cmp < 0:
            return self.left.present(item)
        else:
            return self.right.present(item)

    def print_in_order(self):
        self.left.print_in_order()
        print(self.data)
        self.right.print_in_order()


# === Examples ===
class Examples:
    def __init__(self):
        self.b1 = Book("Harry Potter", 20)
        self.b2 = Book("Alchemist", 10)
        self.b3 = Book("Percy Jackson", 25)
        self.b4 = Book("The Hobbit", 15)
        self.b5 = Book("1984", 12)
        self.b6 = Book("NotThere", 0)

    def test_insert_by_title(self):
        tree = Leaf(by_title)
        tree = tree.insert(self.b1)
        tree = tree.insert(self.b2)
        tree = tree.insert(self.b3)
        assert tree.present(self.b1)
        assert tree.present(self.b2)
        assert tree.present(self.b3)
        assert not tree.present(self.b4)

    def test_insert_by_price(self):
        tree = Leaf(by_price)
        tree = tree.insert(self.b4)
        tree = tree.insert(self.b5)
        assert tree.present(self.b4)
        assert tree.present(self.b5)
        assert not tree.present(self.b6)

    def test_present_edge_cases(self):
        tree = Leaf(by_title)
        assert not tree.present(self.b1)

    def test_insert_and_structure(self):
        tree = Leaf(by_price)
        tree = tree.insert(self.b1)
        tree = tree.insert(self.b2)
        tree = tree.insert(self.b3)
        tree = tree.insert(self.b4)
        tree = tree.insert(self.b5)
        assert tree.present(self.b1)
        assert tree.present(self.b2)
        assert tree.present(self.b5)

# Run tests manually
if __name__ == "__main__":
    ex = Examples()
    ex.test_insert_by_title()
    ex.test_insert_by_price()
    ex.test_present_edge_cases()
    ex.test_insert_and_structure()
    print("All tests passed.")
