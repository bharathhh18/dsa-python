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

#Find the diametre means longest path in the tree
diametre=[0]
def solve(node):
    if node==None:
        return 0
    leftHeight=solve(node.left)
    rightHeight=solve(node.right)
    diametre[0]=max(diametre[0],leftHeight+rightHeight)
    return 1+max(leftHeight,rightHeight)
solve(one)
print(diametre[0])