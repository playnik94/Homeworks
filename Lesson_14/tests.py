class Tree:
    def __init__(self, id_node):
        self.id_node = id_node
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.id_node)

    def inserts(self, id_node):
        if not self.id_node:
            self.id_node = id_node
            return

        if self.id_node == id_node:
            return

        if id_node < self.id_node:
            if self.left:
                self.left.inserts(id_node)
                return
            self.left = Tree(id_node)
            return

        if self.right:
            self.right.inserts(id_node)
            return
        self.right = Tree(id_node)