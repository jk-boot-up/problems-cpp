#pragma once

#include <vector>

class MinEdgeReversals {
    std::vector<std::vector<std::vector<int>>> adj;

public:
    std::vector<int> minEdgeReversals(int n, const std::vector<std::vector<int>>& edges) {
        adj = {};
        for (int i = 0; i < n; ++i) adj.emplace_back();
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back({e[1], 0});
            adj[e[1]].push_back({e[0], 1});
        }
        std::vector<int> answer(n);
        for (int i = 0; i < n; ++i) answer[i] = walk(i, -1);
        return answer;
    }

private:
    int walk(int u, int parent) {
        int cost = 0;
        for (const std::vector<int>& e : adj[u])
            if (e[0] != parent) cost += e[1] + walk(e[0], u);
        return cost;
    }
};
