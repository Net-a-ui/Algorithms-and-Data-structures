#binary Search Tree implementation for managing inventory records
class Node:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None

#Binary Search Tree class for managing inventory records
class BinarySearchTree:
    def __init__(self):
        self.root = None

    #find a node with the given key in the subtree rooted at 'node'
    #returns the node if found, otherwise None
    def find(self, node, key):
        if node is None:
            return None
        if key == node.key:
            return node
        if key < node.key:
            return self.find(node.left, key)
        return self.find(node.right, key)

    #insert a new node with the given key and data into the subtree rooted at 'node'
    #returns the new root of the subtree
    def insert(self, node, key, data):
        if node is None:
            return Node(key, data)
        if key == node.key:
            print("Duplicate key rejected:", key)
            return node
        if key < node.key:
            node.left = self.insert(node.left, key, data)
        else:
            node.right = self.insert(node.right, key, data)
        return node

    #add a new record to the tree
    #returns True if added successfully, False if duplicate key
    def add(self, data):
        key = int(data[0])
        if self.find(self.root, key) is not None:
            print("Duplicate key rejected:", key)
            return False
        self.root = self.insert(self.root, key, data)
        return True

    #perform inorder traversal of the subtree rooted at 'node'
    #returns a list of node data in inorder sequence
    def inorder(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.inorder(node.left, result)
            result.append(node.data)
            self.inorder(node.right, result)
        return result

    #perform postorder traversal of the subtree rooted at 'node'
    #returns a list of (key, data) tuples in postorder sequence
    def postorder(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.postorder(node.left, result)
            self.postorder(node.right, result)
            result.append((node.key, node.data))
        return result

    #detach the node with the given key from the subtree rooted at 'node'
    #returns the new root of the subtree
    def detach(self, node, key):
        if node is None:
            return None
        if key < node.key:
            if node.left and node.left.key == key:
                node.left = None
            else:
                self.detach(node.left, key)
        elif key > node.key:
            if node.right and node.right.key == key:
                node.right = None
            else:
                self.detach(node.right, key)
        return node
    #delete the node with the given key from the tree
    #returns True if deleted successfully, False if not found
    def delete(self, key):
        target = self.find(self.root, key)
        if target is None:
            print("Record not found.")
            return False

        copied = self.postorder(target)

        if target is self.root:
            self.root = None
        elif target.left is None and target.right is None:
            self.detach(self.root, key)
            return True
        else:
            self.detach(self.root, key)

        for old_key, data in copied:
            if old_key != key:
                self.root = self.insert(self.root, old_key, data)
        return True

    #update the field of the record with the given key
    #returns True if updated successfully, False if not found
    def update(self, key, field, value):
        node = self.find(self.root, key)
        if node is None:
            return False
        new_record = list(node.data)
        new_record[field] = value
        node.data = tuple(new_record)
        return True

#Load records from a file into a binary search tree
def load_records(filename):
    tree = BinarySearchTree()
    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split("\t")
            if len(parts) == 6:
                record = (
                    int(parts[0]), parts[1], parts[2],
                    parts[3], parts[4], int(parts[5])
                )
                tree.add(record)
    return tree


#Display a record
def show(record):
    print("\nItem Number:", record[0])
    print("Item:", record[1])
    print("Cost:", record[2])
    print("Type:", record[3])
    print("Category:", record[4])
    print("Quantity in Stock:", record[5])

#Add a new record to the tree
def add_record(tree):
    #prompt the user for the details of the new record
    try:
        key = int(input("Enter Item Number: "))
        if tree.find(tree.root, key):
            print("Duplicate key rejected.")
            return
        record = (
            key,
            input("Enter Item: "),
            input("Enter Cost: "),
            input("Enter Type: "),
            input("Enter Category: "),
            int(input("Enter Quantity in Stock: "))
        )
    except ValueError:
        print("Invalid number.")
        return
    #show the record and ask for confirmation before adding it to the tree
    show(record)
    if input("Add this record? (Y/N): ").upper() == "Y":
        tree.add(record)
        print("Record added.")


#Change an existing record
def change_record(tree, node):
    print("\n1. Item\n2. Cost\n3. Type\n4. Category\n5. Quantity in Stock")
    choice = input("Which attribute should change? ")
    fields = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5}
    if choice not in fields:
        print("Invalid selection.")
        return
    #get the current value of the selected field
    field = fields[choice]
    value = input("Enter new value: ")
    if field == 5:
        try:
            value = int(value)
        except ValueError:
            print("Quantity must be an integer.")
            return
    #create a new record with the updated value
    new_record = list(node.data)
    new_record[field] = value
    new_record = tuple(new_record)
    show(new_record)
    if input("Save this change? (Y/N): ").upper() == "Y":
        tree.update(node.key, field, value)
        print("Record updated.")

#Find a record by key and allow the user to change or delete it
def find_record(tree):
    try:
        key = int(input("Enter Item Number: "))
    except ValueError:
        print("Item Number must be an integer.")
        return
    #search for the node with the given key in the tree
    node = tree.find(tree.root, key)
    if node is None:
        print("Record not found.")
        return
    #display the found record and present options to change or delete it
    show(node.data)
    print("\n1. Change\n2. Delete\n3. Return")
    choice = input("Option: ")
    if choice == "1":
        change_record(tree, node)
    elif choice == "2":
        if input("Delete this record? (Y/N): ").upper() == "Y":
            tree.delete(key)
            print("Record deleted.")

    #main program loop for interacting with the BST
def main():
    try:
        tree = load_records("garden.txt")
    except FileNotFoundError:
        print("garden.txt not found. Put it beside this program.")
        return
    #display the number of records loaded into the BST
    print("BST loaded:", len(tree.inorder(tree.root)), "records")

    while True:
        print("\n===== BST MENU =====")
        print("A. Add a New Tuple")
        print("B. Find a Record")
        print("C. Display All Records")
        print("D. Quit")
        choice = input("Option: ").upper()

        if choice == "A":
            add_record(tree)
        elif choice == "B":
            find_record(tree)
        elif choice == "C":
            for record in tree.inorder(tree.root):
                show(record)
        elif choice == "D":
            print("Program ended.")
            break
        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
