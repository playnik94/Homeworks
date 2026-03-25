import binarytree
from binarytree import *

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

    def new_element(self, news):
        self.news = self.id_node, self.news
        news = build(self.news)
        return news


root = Tree(12,)
root.left = Tree(9)
root.right = Tree(10)
root.new_element = Tree(7)

print(root.new_element)
