#postorder traversal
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

three.left=two
three.right=nine
eight.left=one
eight.right=six
four.left=eight
four.right=ten
five.left=three
five.right=four

def postorder(node):
    if node==None:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.value,end=" ")

postorder(five)