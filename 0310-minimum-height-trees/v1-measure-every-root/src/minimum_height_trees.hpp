#pragma once

#include <algorithm>
#include <vector>

class MinimumHeightTrees {
    std::vector<std::vector<int>> adj;

public:
    std::vector<int> findMinHeightTrees(int n, const std::vector<std::vector<int>>& edges) {
        adj = {};
        for (int i = 0; i < n; ++i) adj.emplace_back();
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
        }
        std::vector<int> best;
        int lowest = n;
        for (int i = 0; i < n; ++i) {
            int h = height(i, -1);
            if (h < lowest) {
                lowest = h;
                best.clear();
            }
            if (h == lowest) best.push_back(i);
        }
        return best;
    }

private:
    int height(int x, int parent) {
        int h = 0;
        for (int y : adj[x])
            if (y != parent) h = std::max(h, 1 + height(y, x));
        return h;
    }
};
