import heapq


class Graph:

  def __init__(self, num_vertices):
    self.V = num_vertices
    # Adjacency list representation: node -> list of (neighbor, weight)
    self.adj = {i: [] for i in range(num_vertices)}

  def add_edge(self, u, v, weight):
    # Undirected graph: add edge in both directions
    self.adj[u].append((v, weight))
    self.adj[v].append((u, weight))

  def prim_mst(self, start_node=0):
    # Track visited nodes to avoid cycles and growing outside MST
    visited = [False] * self.V

    # Priority queue stores tuples of: (weight, current_node, parent_node)
    min_heap = [(0, start_node, -1)]

    mst = []
    total_weight = 0

    while min_heap and len(mst) < self.V:
      weight, u, parent = heapq.heappop(min_heap)

      # If node u is already in MST, skip it
      if visited[u]:
        continue

      # Include node u in MST
      visited[u] = True
      total_weight += weight

      # Append edge to MST (skip dummy root parent -1)
      if parent != -1:
        mst.append((parent, u, weight))

      # Traverse all adjacent vertices of u
      for neighbor, edge_weight in self.adj[u]:
        if not visited[neighbor]:
          # Push potential outgoing edges into min-heap
          heapq.heappush(min_heap, (edge_weight, neighbor, u))

    return mst, total_weight


if __name__ == "__main__":
  # Take graph size from user input
  num_vertices = int(input("Enter number of vertices: "))
  num_edges = int(input("Enter number of edges: "))

  g = Graph(num_vertices)

  print(
      "\nEnter each edge in the format: source destination weight (e.g., 0 1"
      " 4)"
  )
  for i in range(num_edges):
    u, v, w = map(int, input(f"Edge {i + 1}: ").split())
    g.add_edge(u, v, w)

  # Compute MST starting from node 0
  mst_edges, min_cost = g.prim_mst(start_node=0)

  # Display results
  if len(mst_edges) < num_vertices - 1:
    print(
        "\nWarning: Graph is disconnected! MST cannot reach all vertices."
    )

  print("\nEdges in the Minimum Spanning Tree (Prim's):")
  for u, v, w in mst_edges:
    print(f"  {u} -- {v} == {w}")
  print(f"\nMinimum Cost of Spanning Tree: {min_cost}")