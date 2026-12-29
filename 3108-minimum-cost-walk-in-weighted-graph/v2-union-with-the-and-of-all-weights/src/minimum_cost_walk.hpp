#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinimumCostWalk {
public:
    std::vector<int> minimumCost(int n, const std::vector<std::vector<int>>& edges,
                                 const std::vector<std::vector<int>>& query) {
        std::vector<int> parent(n);
        std::vector<int> cost(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        std::fill(cost.begin(), cost.end(), -1);  // all bits set
        for (const std::vector<int>& e : edges) {
            int a = find(parent, e[0]), b = find(parent, e[1]);
            parent[a] = b;
            cost[b] &= cost[a] & e[2];
        }
        std::vector<int> out(query.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            int a = find(parent, query[i][0]);
            out[i] = a == find(parent, query[i][1]) ? cost[a] : -1;
        }
        return out;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
