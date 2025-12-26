from typing import List, Tuple


class GroupKnapsackWithCount:
    def __init__(self):
        self.NEG_INF = float('-inf')

    def solve(
            self,
            groups: List[List[Tuple[int, int]]],  # 每组物品: [(v,w), ...]
            capacity: int,
            min_count: int = 0,  # 最小物品数量（可选）
            max_count: int = float('inf')  # 最大物品数量（可选）
    ) -> Tuple[int, List[int]]:
        """
        分组背包 + 物品总数量约束
        每组最多选1个物品，总选物品个数在 [min_count, max_count] 之间

        返回: (最大价值, 每组选择的物品索引列表，-1表示没选)
        """
        n_groups = len(groups)
        # 假设 max_count 不会太大，否则需优化
        max_c = min(max_count, n_groups) if max_count != float('inf') else n_groups

        # dp[j][k] : 容量j，恰好选k个物品的最大价值
        dp = [[self.NEG_INF] * (max_c + 1) for _ in range(capacity + 1)]
        dp[0][0] = 0

        # 用于回溯：记录 (prev_j, prev_k, group_idx, item_idx_in_group)
        prev = [[None] * (max_c + 1) for _ in range(capacity + 1)]

        for g in range(n_groups):
            # 必须逆序（防止使用同一组多次）
            for j in range(capacity, -1, -1):
                for cnt in range(max_c, -1, -1):
                    if dp[j][cnt] == self.NEG_INF:
                        continue

                    # 情况1：不选本组任何物品（已经存在）

                    # 情况2：选本组的某一个物品
                    for item_idx, (v, w) in enumerate(groups[g]):
                        if j + w <= capacity and cnt + 1 <= max_c:
                            new_val = dp[j][cnt] + v
                            if new_val > dp[j + w][cnt + 1]:
                                dp[j + w][cnt + 1] = new_val
                                prev[j + w][cnt + 1] = (j, cnt, g, item_idx)

        # 寻找满足数量约束的最优解
        best_value = self.NEG_INF
        best_j, best_k = 0, 0

        for j in range(capacity + 1):
            for k in range(min_count, max_c + 1):
                if dp[j][k] > best_value:
                    best_value = dp[j][k]
                    best_j = j
                    best_k = k

        if best_value == self.NEG_INF:
            return -1, []

        # 回溯选择方案
        selection = [-1] * n_groups  # -1表示该组没选

        j, k = best_j, best_k
        while prev[j][k] is not None:
            prev_j, prev_k, group_idx, item_idx = prev[j][k]
            selection[group_idx] = item_idx
            j, k = prev_j, prev_k

        return int(best_value), selection


# 示例使用
if __name__ == "__main__":
    groups = [
        [(5, 3), (8, 5), (4, 2)],
        [(10, 6), (7, 4)],
        [(6, 3), (9, 5)]
    ]
    capacity = 10
    min_count = 2
    max_count = 3

    solver = GroupKnapsackWithCount()
    max_value, choices = solver.solve(groups, capacity, min_count, max_count)

    print(f"最大价值: {max_value}")
    print(f"每组选择 (物品索引，-1=不选): {choices}")