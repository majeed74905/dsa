class binarySearchTree:
    def __init__(self, val=None):
        self.val = val
        self.left = None
        self.right = None

    def insert(self, val):
        if self.val is None:
            self.val = val
        else:
            if val == self.val:
                return 'No duplicates allowed in the binary search tree'
            if val < self.val:
                if self.left:
                    self.left.insert(val)
                else:
                    self.left = binarySearchTree(val)
            else:
                if self.right:
                    self.right.insert(val)
                else:
                    self.right = binarySearchTree(val)

    def breadthFirstSearch(self):
        currentNode = self
        bfs_list = []
        queue = []
        queue.insert(0, currentNode)
        while len(queue) > 0:
            currentNode = queue.pop()
            bfs_list.append(currentNode.val)
            if currentNode.left:
                queue.insert(0, currentNode.left)
            if currentNode.right:
                queue.insert(0, currentNode.right)
        return bfs_list

    def depthFirstSearch_INorder(self):
        return self.traverseInOrder([])

    def depthFirstSearch_PREorder(self):
        return self.traversePreOrder([])

    def depthFirstSearch_POSTorder(self):
        return self.traversePostOrder([])

    def traverseInOrder(self, lst):
        if self.left:
            self.left.traverseInOrder(lst)
        lst.append(self.val)
        if self.right:
            self.right.traverseInOrder(lst)
        return lst

    def traversePreOrder(self, lst):
        lst.append(self.val)
        if self.left:
            self.left.traversePreOrder(lst)
        if self.right:
            self.right.traversePreOrder(lst)
        return lst

    def traversePostOrder(self, lst):
        if self.left:
            self.left.traversePostOrder(lst)
        if self.right:
            self.right.traversePostOrder(lst)
        lst.append(self.val)
        return lst

    def findNodeAndItsParent(self, val, parent=None):
        if val == self.val:
            return self, parent
        if val < self.val:
            if self.left:
                return self.left.findNodeAndItsParent(val, self)
            else:
                return 'Not found'
        else:
            if self.right:
                return self.right.findNodeAndItsParent(val, self)
            else:
                return 'Not found'

    def delete(self, val):
        if self.findNodeAndItsParent(val) == 'Not found':
            return 'Node is not in tree'

        deleting_node, parent_node = self.findNodeAndItsParent(val)
        nodes_effected = deleting_node.traversePreOrder([])

        if len(nodes_effected) == 1:
            if parent_node is not None:
                if parent_node.left == deleting_node:
                    parent_node.left = None
                else:
                    parent_node.right = None
            else:
                self.val = None
                self.left = None
                self.right = None
        else:
            if parent_node is None:
                nodes_effected.remove(deleting_node.val)
                self.left = None
                self.right = None
                self.val = None
                for node in nodes_effected:
                    self.insert(node)
            else:
                nodes_effected.remove(deleting_node.val)
                if parent_node.left == deleting_node:
                    parent_node.left = None
                else:
                    parent_node.right = None

                if parent_node is not None:
                    nodes_effected.remove(parent_node.val)

                for node in nodes_effected:
                    self.insert(node)

        return 'Successfully deleted'


# Example usage with user input:
bst = binarySearchTree()

while True:
    print("\nMENU:")
    print("1. Insert Element")
    print("2. Breadth-First Search")
    print("3. Depth-First Search (In-Order)")
    print("4. Depth-First Search (Pre-Order)")
    print("5. Depth-First Search (Post-Order)")
    print("6. Delete Node")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        element = int(input("Enter the element to insert: "))
        print(bst.insert(element))
    elif choice == "2":
        print("Breadth-First Search:", bst.breadthFirstSearch())
    elif choice == "3":
        print("Depth-First Search (In-Order):", bst.depthFirstSearch_INorder())
    elif choice == "4":
        print("Depth-First Search (Pre-Order):", bst.depthFirstSearch_PREorder())
    elif choice == "5":
        print("Depth-First Search (Post-Order):", bst.depthFirstSearch_POSTorder())
    elif choice == "6":
        node_to_delete = int(input("Enter the node value to delete: "))
        print(bst.delete(node_to_delete))
    elif choice == "7":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter a valid option.")
