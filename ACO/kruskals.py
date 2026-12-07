
class DisjointSet:

  def __init__(self, n):
    self.parent = list(range(n))
    self.rank = [0] * n

  def find(self, u):
    if self.parent[u] != u:
      self.parent[u] = self.find(self.parent[u])  # Path compression
    return self.parent[u]

  def union(self, u, v):
    root_u = self.find(u)
    root_v = self.find(v)

    if root_u != root_v:
      if self.rank[root_u] < self.rank[root_v]:
        root_u, root_v = root_v, root_u
      self.parent[root_v] = root_u
      if self.rank[root_u] == self.rank[root_v]:
        self.rank[root_u] += 1
      return True
    return False


class Graph:

  def __init__(self, num_vertices):
    self.V = num_vertices
    self.edges = []  # List of tuples: (weight, u, v)

  def add_edge(self, u, v, weight):
    self.edges.append((weight, u, v))

  def kruskal_mst(self):
    # Step 1: Greedy selection - Sort edges by weight
    self.edges.sort()

    dsu = DisjointSet(self.V)
    mst = []
    total_weight = 0

    # Step 2: Pick smallest edges that do not form a cycle
    for weight, u, v in self.edges:
      if dsu.union(u, v):
        mst.append((u, v, weight))
        total_weight += weight

        if len(mst) == self.V - 1:
          break

    return mst, total_weight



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

# Compute MST
mst_edges, min_cost = g.kruskal_mst()

# Display results
if len(mst_edges) < num_vertices - 1:
    print(
        "\nWarning: Graph is disconnected! MST cannot cover all vertices."
    )

print("\nEdges in the Minimum Spanning Tree:")
for u, v, w in mst_edges:
    print(f"  {u} -- {v} == {w}")
print(f"\nMinimum Cost of Spanning Tree: {min_cost}")