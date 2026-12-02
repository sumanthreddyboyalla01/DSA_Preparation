from collections import defaultdict


class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
    n = len(s)
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
      while parent[x] != x:
        parent[x] = parent[parent[x]]  # Path halving
        x = parent[x]
      return x

    def union(a: int, b: int) -> None:
      ra, rb = find(a), find(b)
      if ra == rb:
        return
      if rank[ra] < rank[rb]:
        ra, rb = rb, ra
      parent[rb] = ra
      if rank[ra] == rank[rb]:
        rank[ra] += 1

    for a, b in pairs:
      union(a, b)

    # Group indices by their connected component root
    groups: dict[int, list[int]] = defaultdict(list)
    for idx in range(n):
      groups[find(idx)].append(idx)

    result = list(s)
    for indices in groups.values():
      # indices is already in ascending order because idx iterates 0..n-1
      chars = sorted(result[i] for i in indices)
      for idx, ch in zip(indices, chars):
        result[idx] = ch

    return "".join(result)