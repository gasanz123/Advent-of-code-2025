from collections import defaultdict
d = defaultdict(list)
counter = 0


def dfs(node, dest, graph, visited, count):

    # If destination is reached, 
    # increment count
    if node == dest:
        count[0] += 1
        return

    # Mark current node as visited
    visited.add(node)

    # Explore all unvisited neighbors
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, dest, graph, visited, count)

    # Backtrack: unmark the node 
    # before returning
    visited.remove(node)

def countPaths(graph, source, destination):

    # Track visited nodes
    visited = set()
    count = [0]

    # Start DFS from source
    dfs(source, destination, graph, visited, count)

    return count[0]

with open("input.txt", 'r') as f:
    for i in f:
        line = i.strip().split(":")
        entries = line[1].split(" ")

        for j in entries:
            if(j != ''):
                d[line[0]].append(j)

    print(countPaths(d, 'you', 'out'))


