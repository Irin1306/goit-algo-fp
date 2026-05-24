from collections import deque
from inspect import stack
import matplotlib.colors as mcolors

from task_4 import root, draw_tree


def dfs_visual(root): 
    if root is None:
        return

    stack = [root] 
    visited_order = [] 

    while stack: 
        node = stack.pop() 
        visited_order.append(node)
 
        if node.right:
            stack.append(node.right) 
        if node.left:
            stack.append(node.left)  

    # Генерація кольорів
    colors = generate_colors(len(visited_order))

    # Фарбування вузлів
    for i, node in enumerate(visited_order):
        node.color = colors[i]  

    draw_tree(root, "DFS Traversal")  

def bfs_visual(root): 
    if root is None:
        return

    queue = deque([root]) 
    visited_order = [] 

    while queue: 
        node = queue.popleft() 
        visited_order.append(node) 
        
        if node.left:
            queue.append(node.left) 
        if node.right:
            queue.append(node.right)

    # Генерація кольорів
    colors = generate_colors(len(visited_order))

    # Фарбування вузлів
    for i, node in enumerate(visited_order):
        node.color = colors[i]    
        
    draw_tree(root, "BFS Traversal")


def generate_colors(n): 
    colors = []

    start = mcolors.to_rgb("#F708F3")
    end = mcolors.to_rgb("#EFDEEEFF")

    for i in range(n): 
        ratio = i / max(n - 1, 1)

        r = start[0] + (end[0] - start[0]) * ratio
        g = start[1] + (end[1] - start[1]) * ratio
        b = start[2] + (end[2] - start[2]) * ratio

        colors.append(
            mcolors.to_hex((r, g, b))
        )

    return colors   
 

if __name__ == "__main__":
    print("DFS Visualization:")
    dfs_visual(root)

    print("BFS Visualization:")
    bfs_visual(root)