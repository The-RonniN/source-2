class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        return root

    def search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search(root.left, key)
        return self.search(root.right, key)

    def delete(self, root, key):
        if root is None:
            return root
        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            min_node = self.get_min_value_node(root.right)
            root.key = min_node.key
            root.right = self.delete(root.right, min_node.key)
        return root

    def get_min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)

if __name__ == "__main__":
    tree = BST()
    root = None

    for key in [50, 34, 25, 78, 11, 90, 49]:
        root = tree.insert(root, key)

    print("Inorder traversal (should be sorted):")
    tree.inorder(root)
    print("\n")

    key_to_search = int(input("Enter key to search: "))
    result = tree.search(root, key_to_search)
    if result:
        print(f"Key {key_to_search} found in the BST.")
    else:
        print(f"Key {key_to_search} not found in the BST.")

    key_to_delete = int(input("\nEnter key to delete: "))
    root = tree.delete(root, key_to_delete)

    print(f"\nAfter deleting {key_to_delete}, inorder traversal:")
    tree.inorder(root)
    print()
