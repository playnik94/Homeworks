# import binarytree
# from binarytree import *
# class Tree:
#
#     def __init__(self, id_node):
#         self.id_node = id_node
#         self.left = None
#         self.right = None
#
#     def __str__(self):
#         return str(self.id_node)
#
#     def add_child(self, id_node):
#         if id_node == self.id_node:
#             return
#
#         if id_node < self.id_node:
#
#             if self.left:
#                 self.left.add_child(id_node)
#             else:
#                 self.left = Tree(id_node)
#
#
#         else:
#             if self.right:
#                 self.right.add_child()
#             else:
#                 self.right = Tree(id_node)
#
#
#
#     def in_order_traversal(self):
#         elements = []
#
#         if self.left:
#             elements += self.left.in_order_traversal()
#
#         elements.append(self.id_node)
#
#         if self.right:
#             elements += self.right.in_order_traversal()
#
#         return elements
#
#
# def build_tree(id_node):
#     root = Tree(id_node[0])
#
#     for i in range(1, len(id_node)):
#         root.add_child(id_node[i])
#     return root
#
#
# if __name__ == '__main__':
#     numbers = [12, 3, 1, 20]
#     numbers_tree = build_tree(numbers)
#     print(numbers_tree.in_order_traversal())


#     def new_element(self, new):
#         if new < self.data:
#             if self.left:
#                 self.left.insert(new)
#             else:
#                 self.left = Tree(new)
#         elif new > self.data:
#             if self.right:
#                 self.right.insert(new)
#             else:
#                 self.right = Tree(new)
#                 print(self.new)
#
#     def build_tree(self, new):
#         if self.new:
#             self.id_node = new
#             if new == self.id_node:
#                 self.id_node == build(new)
#                 print(self.new)
#
# tr = [8,10,14,12,7,5,6]
# tree = Tree(8)
# tree.right = Tree(10)
# tree.left = Tree(7)
# tree.new_element(tree.build_tree(9))
# print(tree.build_tree)





# tree = Tree(7)
# tree.insert(7)
# tree.insert(12)
# tree.insert(8)
# tree.insert(22)
# tree.insert(14)
# tree.print_tree()


  #
  # def build_tree(self, new):
  #       if self.id_node == new:
  #           new.append(Tree)
  #           print(Tree)

# spisok = [8,6,10,5,3,1]
# root = Tree(8)
# root.left = Tree(6)
# root.right = Tree(10)
#
# root.build_tree = build(spisok)
# print(root.build_tree)
# new_spisok = []
# for x in root.build_tree:
#     new_spisok.append(x + spisok)
# root.build_tree = new_spisok
# print(new_spisok)

#
# def build_tree(self, new):
#     if self.id_node:
#         if new < self.id_node:
#             if self.left is None:
#                 self.left = Tree(new)
#             else:
#                 self.left.insert(new)
#         elif new > self.id_node:
#             if self.right is None:
#                 self.right = Tree(new)
#             else:
#                 self.right.insert(new)
#     else:
#         self.id_node = new