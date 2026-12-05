#Creation on binary trees
class node:
    def __init__(self,value):
        self.value=value
        self.right=None
        self.left=None

drinks=node("drinks")
hot=node("hot")
cold=node("cold")
coffee=node("coffee")
tea=node("tea")
cola=node("cola")
fanta=node("fanta")

hot.left=tea
hot.right=coffee

cold.left=cola
cold.right=fanta

drinks.left=hot
drinks.right=cold

print(drinks.left.left.value)