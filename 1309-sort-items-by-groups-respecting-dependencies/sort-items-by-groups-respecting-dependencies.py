from collections import defaultdict, deque


class Solution:

    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Step 1: Give every ungrouped item (-1) its own unique group ID
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        # Step 2: Build item graph and group graph
        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_adj: list[set[int]] = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                # Item dependency: prev -> curr
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                # Group dependency: group[prev] -> group[curr] if different groups
                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_adj[prev_group]:
                    group_adj[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(adj, indegree: list[int], num_nodes: int) -> list[int]:
            q = deque([i for i in range(num_nodes) if indegree[i] == 0])
            order = []
            while q:
                node = q.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == num_nodes else []

        # Step 3: Topological sort on groups and items
        sorted_groups = topo_sort(group_adj, group_indegree, total_groups)
        if not sorted_groups:
            return []

        sorted_items = topo_sort(item_adj, item_indegree, n)
        if not sorted_items:
            return []

        # Step 4: Bucket sorted items by group, then emit in group topo order
        items_by_group: dict[int, list[int]] = defaultdict(list)
        for item in sorted_items:
            items_by_group[group[item]].append(item)

        result: list[int] = []
        for grp in sorted_groups:
            result.extend(items_by_group[grp])

        return result