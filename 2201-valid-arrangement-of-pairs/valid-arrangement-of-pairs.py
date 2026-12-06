from collections import defaultdict


class Solution:

  def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
    adj: dict[int, list[int]] = defaultdict(list)
    in_deg: dict[int, int] = defaultdict(int)
    out_deg: dict[int, int] = defaultdict(int)

    for u, v in pairs:
      adj[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1

    # Find start node for Eulerian path if one exists
    start = pairs[0][0]
    for node in out_deg:
      if out_deg[node] - in_deg[node] == 1:
        start = node
        break

    path: list[int] = []
    stack: list[int] = [start]

    while stack:
      curr = stack[-1]
      if adj[curr]:
        nxt = adj[curr].pop()
        stack.append(nxt)
      else:
        path.append(stack.pop())

    path.reverse()
    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]