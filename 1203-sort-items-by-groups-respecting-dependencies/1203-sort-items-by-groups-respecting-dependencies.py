from collections import defaultdict, deque


class Solution:

  def sortItems(
      self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
  ) -> list[int]:
    # 1. Give each ungrouped item (-1) its own unique group ID
    next_group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = next_group_id
        next_group_id += 1

    total_groups = next_group_id

    # 2. Build item graph and group graph
    item_adj = defaultdict(list)
    item_indegree = [0] * n

    group_adj = defaultdict(set)
    group_indegree = [0] * total_groups

    for curr in range(n):
      curr_grp = group[curr]
      for prev in beforeItems[curr]:
        # Item dependency: prev -> curr
        item_adj[prev].append(curr)
        item_indegree[curr] += 1

        # Group dependency: only when belonging to different groups
        prev_grp = group[prev]
        if prev_grp != curr_grp and curr_grp not in group_adj[prev_grp]:
          group_adj[prev_grp].add(curr_grp)
          group_indegree[curr_grp] += 1

    def topo_sort(num_nodes: int, adj, indegree: list[int]) -> list[int]:
      q = deque([u for u in range(num_nodes) if indegree[u] == 0])
      order = []
      while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
          indegree[v] -= 1
          if indegree[v] == 0:
            q.append(v)
      return order if len(order) == num_nodes else []

    # 3. Topological sort on items and on groups
    ordered_items = topo_sort(n, item_adj, item_indegree)
    if not ordered_items:
      return []

    ordered_groups = topo_sort(total_groups, group_adj, group_indegree)
    if not ordered_groups:
      return []

    # 4. Bucket sorted items by their group and stitch together
    grouped_items = defaultdict(list)
    for item in ordered_items:
      grouped_items[group[item]].append(item)

    result = []
    for grp in ordered_groups:
      result.extend(grouped_items[grp])

    return result