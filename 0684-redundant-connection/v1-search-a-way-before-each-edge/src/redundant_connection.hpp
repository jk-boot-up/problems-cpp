#pragma once

#include <vector>

class RedundantConnection {
public:
    std::vector<int> findRedundantConnection(const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> graph(edges.size() + 1);
        for (const std::vector<int>& edge : edges) {
            std::vector<bool> seen(graph.size());
            if (connected(graph, edge[0], edge[1], seen)) return edge;
            graph[edge[0]].push_back(edge[1]);
            graph[edge[1]].push_back(edge[0]);
        }
        return {};
    }

private:
    bool connected(const std::vector<std::vector<int>>& graph, int node, int goal, std::vector<bool>& seen) {
        if (node == goal) return true;
        seen[node] = true;
        for (int next : graph[node])
            if (!seen[next] && connected(graph, next, goal, seen)) return true;
        return false;
    }
};
