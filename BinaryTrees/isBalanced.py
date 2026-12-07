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

#Check whether the tree is balanced or not
# #the absoulute value of leftHeight - rightHeight should not be greater than one
def solve(node):
    if node is None:
        return 0
    lh=solve(node.left)
    if lh==-1:
        return -1
    rh=solve(node.right)
    if rh==-1:
        return -1
    if abs(lh-rh)>1:
        return -1
    return 1+max(lh,rh)
x=solve(one)
if x==-1:
    print(False)
else:
    print(True)