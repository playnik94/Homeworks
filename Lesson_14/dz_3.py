
class Tree:

    def __init__(self, id_node):
        self.id_node = id_node
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.id_node)


    def insert(self, id_node):
        if self.id_node:
            if id_node < self.id_node:
                if self.left is None:
                    self.left = Tree(id_node)
                else:
                    self.left.insert(id_node)
            elif id_node > self.id_node:
                if self.right is None:
                    self.right = Tree(id_node)
                else:
                    self.right.insert(id_node)
        else:
            self.id_node = id_node

    def findval(self, find_val):
        if find_val < self.id_node:
            if self.left is None:
                return str(find_val) + " Not Found"
            return self.left.findval(find_val)
        elif find_val > self.id_node:
            if self.right is None:
                return str(find_val) + " Not Found"
            return self.right.findval(find_val)
        else:
            print(str(self.id_node) + ' is found')

    def news_appends(self, new):
        self.new = new
        print(self.id_node, + self.left, + self.right, + self.new )


tree = Tree(1)
tree.left = Tree(2)
tree.left.left = Tree(3)
tree.left.right = Tree(4)
tree.right = Tree(5)

tree.insert(7)
tree.insert(12)
tree.insert(8)
tree.insert(22)
tree.insert(14)
binarytree = build(tree.news_appends(Tree))