#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MostProfitablePath {
public:
    int mostProfitablePath(const std::vector<std::vector<int>>& edges, int bob, const std::vector<int>& amount) {
        int n = std::ssize(amount);
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> parent(n);
        std::vector<int> depth(n);
        std::vector<int> order(n);
        std::vector<int> income = amount;
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; ++i) {
            for (int to : next[order[i]]) {
                if (to == parent[order[i]]) continue;
                parent[to] = order[i];
                depth[to] = depth[order[i]] + 1;
                order[found++] = to;
            }
        }
        for (int node = bob, time = 0; time <= depth[node]; node = parent[node], ++time) {
            income[node] = time < depth[node] ? 0 : income[node] / 2;
            if (node == 0) break;
        }
        int best = INT_MIN;
        for (int node : order) {
            if (node == 0) continue;
            income[node] += income[parent[node]];
            if (std::ssize(next[node]) == 1) best = std::max(best, income[node]);
        }
        return best;
    }
};
