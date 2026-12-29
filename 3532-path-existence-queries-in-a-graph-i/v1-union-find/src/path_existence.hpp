#pragma once

#include <iterator>
#include <vector>

class PathExistence {
public:
    std::vector<bool> pathExistenceQueries(int n, const std::vector<int>& nums, int maxDiff,
                                           const std::vector<std::vector<int>>& queries) {
        std::vector<int> parent(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        for (int i = 1; i < n; ++i)
            if (nums[i] - nums[i - 1] <= maxDiff) parent[find(parent, i)] = find(parent, i - 1);
        std::vector<bool> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = find(parent, queries[i][0]) == find(parent, queries[i][1]);
        return out;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
