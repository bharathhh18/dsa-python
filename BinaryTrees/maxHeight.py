class node:
    def __init__(self,value):
        self.value=value
        self.right=None
        self.left=None
one=node(1)
two=node(2)
three=node(3)
four=node(4)
five=node(5)
six=node(6)
seven=node(7)
eight=node(8)
nine=node(9)
ten=node(10)

one.left=two
one.right=three
two.left=four
two.right=five
three.left=six 
three.right=seven

#Find the maximum height of the tree 
#Recursive method
#TimeC -> o(N)
#SpaceC -> O(H) h means height of the tree
def solve(node):
    if node==None:
        return 0
    rightHeight=solve(node.right)
    leftHeight=solve(node.left)
    return 1+max(rightHeight,leftHeight)
x=solve(one)
print(x)

#Find the height of the tree 
#Iterative method
#TimeC -> O(N)
#SpaceC -> O(N)
from collections import deque
def solveI(root):
    queue=deque([])
    queue.append(root)
    height=0
    while len(queue)!=0:
        level_size=len(queue)
        height+=1
        for _ in range(level_size):
            e=queue.popleft()
            if e.left is not None:
                queue.append(e.left)
            if e.right is not None:
                queue.append(e.right)
    return height
print(solveI(one))

    