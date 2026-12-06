from collections import defaultdict


class Solution:

  def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
    graph = defaultdict(list)
    out_deg = defaultdict(int)
    in_deg = defaultdict(int)

    for u, v in pairs:
      graph[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1

    start = pairs[0][0]
    for node in out_deg:
      if out_deg[node] - in_deg[node] == 1:
        start = node
        break

    route = []
    stack = [start]

    while stack:
      curr = stack[-1]
      if graph[curr]:
        stack.append(graph[curr].pop())
      else:
        route.append(stack.pop())

    route.reverse()
    return [[route[i], route[i + 1]] for i in range(len(route) - 1)]