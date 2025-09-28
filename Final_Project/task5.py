import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class TreeNode:
    def __init__(self, val):
        self.left = None
        self.right = None
        self.val = val
        self.id = str(uuid.uuid4())


def build_tree():
    root = TreeNode(0)
    root.left, root.right = TreeNode(4), TreeNode(1)
    root.left.left, root.left.right = TreeNode(5), TreeNode(10)
    root.right.left = TreeNode(3)
    return root

def tree_to_graph(root):
    g = nx.DiGraph()
    pos = {root.id: (0, 0)}

    def _add(node, x=0, y=0, layer=1):
        if not node: return
        g.add_node(node.id, label=node.val)
        if node.left:
            g.add_edge(node.id, node.left.id)
            pos[node.left.id] = (x - 1/(2**layer), y - 1)
            _add(node.left, x - 1/(2**layer), y - 1, layer + 1)
        if node.right:
            g.add_edge(node.id, node.right.id)
            pos[node.right.id] = (x + 1/(2**layer), y - 1)
            _add(node.right, x + 1/(2**layer), y - 1, layer + 1)
    _add(root)
    return g, pos


def color_gradient(n, start_color, end_color):
    return [(
        start_color[i] + (end_color[i]-start_color[i]) * idx // max(1,n-1)
    ) for idx in range(n) for i in range(3)]

def rgb_to_hex(rgb):
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def visualize_traversal(root, method="bfs"):
    g, pos = tree_to_graph(root)
    order = []

    if method=="bfs":
        q = deque([root])
        while q:
            node = q.popleft()
            order.append(node.id)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        colors = [(30,60,180),(150,200,255)]  
    else:
        stack = [root]
        while stack:
            node = stack.pop()
            order.append(node.id)
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)
        colors = [(180,30,30),(255,150,150)]  

    n = len(order)
    node_colors = [rgb_to_hex(tuple(
        colors[0][i] + (colors[1][i]-colors[0][i]) * idx // max(1,n-1)
        for i in range(3)
    )) for idx in range(n)]
    color_map = {nid: node_colors[i] for i, nid in enumerate(order)}

    plt.figure(figsize=(8,5))
    nx.draw(g, pos, labels={n[0]: n[1]['label'] for n in g.nodes(data=True)},
            node_color=[color_map.get(n[0]) for n in g.nodes(data=True)],
            node_size=1200, arrows=False)
    plt.title(f"{method.upper()} (темний -> світлий)")
    plt.show()

if __name__ == "__main__":
    root = build_tree()
    visualize_traversal(root, "bfs")
    visualize_traversal(root, "dfs")

