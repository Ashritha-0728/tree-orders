# Binary Search Tree Implementation in Python
#includes finding max and min ele
# and deleting a node
#updating a node, finding floor
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def binarysearch(root, value):
    if root is None:
        return TreeNode(value)
    if value < root.data:
        root.left = binarysearch(root.left, value)
    elif value > root.data:
        root.right = binarysearch(root.right, value)
    return root
def preorder(root):
    if root is None:
        return
    print(root.data,end=" ")
    preorder(root.left)
    preorder(root.right)
def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.data,end=" ")
    inorder(root.right)
def postorder(root):
    if root is None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.data,end=" ")
def search(root, ele):
    if root is None:
        return False
    if root.data == ele:
        return True
    elif ele < root.data:
        return search(root.left, ele)
    else:
        return search(root.right, ele)
def find_max(root):
    if root is None:
        return None
    while root.right:
        root = root.right
    return root.data
def find_min(root):
    if root is None:
        return None
    while root.left:
        root = root.left
    return root.data
def delete_node(root, value):
    #node with only one child or no child
    if root is None:
        return root
    if value < root.data:
        root.left = delete_node(root.left, value)
    elif value > root.data:
        root.right = delete_node(root.right, value)
    else:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        temp = find_min(root.left)
        root.data = temp
        root.left = delete_node(root.left, temp)
    return root
def update_node(root, old_value, new_value):
    root = delete_node(root, old_value)
    root = binarysearch(root, new_value)
    return root
def find_floor(root, x):
    floor = None
    while root:
        if root.data==x:
            return root.data
        elif root.data>x:
            root=root.left
        else:
            floor = root.data
            root = root.right
    return floor
def find_ceil(root, x):
    ceil=None
    while root:
        if root.data==x:
            return root.data
        elif root.data<x:
            root=root.right
        else:
            ceil = root.data
            root = root.left
    return ceil
arr = [8 , 3, 10, 1, 6, 14, 4, 7]
root = None
for value in arr:
    root = binarysearch(root, value)
print("Preorder Traversal:", end=" ")
preorder(root)
print("\nInorder Traversal:", end=" ")
inorder(root)
print("\nPostorder Traversal:", end=" ")
postorder(root)
print(f"\n\nSearch 10: {search(root, 10)}")
print(f"Max value: {find_max(root)}")
print(f"Min value: {find_min(root)}")
root = delete_node(root, 3)
print("After deleting 3:")
print("Preorder Traversal:", end="  ")
preorder(root)
print("\nInorder Traversal:", end="  ")
inorder(root)
print("\nPostorder Traversal:", end="  ")
postorder(root)
print("\n\nSearch 3: ", search(root, 3))
print("Updating node 10 to 15")
root = update_node(root, 10, 15)
print("After updating 10 to 15:")
print("Preorder Traversal:", end="  ")
preorder(root)
print("\nInorder Traversal:", end="  ")
inorder(root)
print("\nPostorder Traversal:", end="  ")
postorder(root)
print("\nThe floor value:",find_floor(root,11))
print("The ceil value:",find_ceil(root,11))



