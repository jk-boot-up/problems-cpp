#pragma once

#include <algorithm>
#include <vector>

class CriticalConnections {
    std::vector<std::vector<int>> adj;
    std::vector<int> order;
    std::vector<int> low;
    int time = 0;
    std::vector<std::vector<int>> bridges;

public:
    std::vector<std::vector<int>> criticalConnections(int n, const std::vector<std::vector<int>>& connections) {
        adj = {};
        for (int i = 0; i < n; ++i) adj.emplace_back();
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back(c[1]);
            adj[c[1]].push_back(c[0]);
        }
        order = std::vector<int>(n);
        low = std::vector<int>(n);
        time = 0;
        bridges = {};
        dfs(0, -1);
        return bridges;
    }

private:
    void dfs(int u, int parent) {
        order[u] = low[u] = ++time;
        for (int v : adj[u]) {
            if (v == parent) continue;
            if (order[v] == 0) dfs(v, u);
            low[u] = std::min(low[u], low[v]);
            if (low[v] > order[u]) bridges.push_back({u, v});
        }
    }
};
