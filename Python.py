import random

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def insert(self, key):
        self.root = self._insert(self.root, key)
    def __init__(self):
        self.root = None

    def orderin_(self, root):
        if root:
            self.orderin_(root.left)
            print(root.key, end=" ")
            self.orderin_(root.right)

    def _insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self._insert(root.left, key)
        else:
            root.right = self._insert(root.right, key)
        return root


def main():
    bst = BST()
    for _ in range(20):
        bst.insert(random.randint(0, 100))
    bst.orderin_(bst.root)

if __name__ == "__main__":
    main()