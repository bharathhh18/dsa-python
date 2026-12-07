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

#breadth first search
from collections import deque
def bfs(node):
    result=[]
    queue=deque([])
    queue.append(node)

    while len(queue)!=0:
        e=queue.popleft()
        result.append(e.value)
        if e.left is not None:
            queue.append(e.left)
        if e.right is not None:
            queue.append(e.right)
    return result

print(bfs(one))




