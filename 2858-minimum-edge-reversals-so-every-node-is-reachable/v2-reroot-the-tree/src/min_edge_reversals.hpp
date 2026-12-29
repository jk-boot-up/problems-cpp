#pragma once

#include <algorithm>
#include <vector>

class MinEdgeReversals {
public:
    std::vector<int> minEdgeReversals(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<std::vector<int>>> adj(n);
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back({e[1], 0});
            adj[e[1]].push_back({e[0], 1});  // going against the edge costs one reversal
        }
        std::vector<int> order(n);
        std::vector<int> parent(n);
        std::vector<int> answer(n);
        std::vector<int> cost(n);
        std::fill(parent.begin(), parent.end(), -1);
        for (int i = 0, size = 1; i < size; ++i) {
            int u = order[i];
            for (const std::vector<int>& e : adj[u]) {
                if (e[0] == parent[u]) continue;
                parent[e[0]] = u;
                cost[e[0]] = e[1];
                answer[0] += e[1];
                order[size++] = e[0];
            }
        }
        for (int i = 1; i < n; ++i) {
            int v = order[i];
            answer[v] = answer[parent[v]] + (cost[v] == 0 ? 1 : -1);
        }
        return answer;
    }
};
