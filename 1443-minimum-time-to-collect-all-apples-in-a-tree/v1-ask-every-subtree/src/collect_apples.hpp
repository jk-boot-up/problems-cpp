#pragma once

#include <vector>

class CollectApples {
public:
    int minTime(int n, const std::vector<std::vector<int>>& edges, const std::vector<bool>& hasApple) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        return time(graph, hasApple, 0, -1);
    }

private:
    int time(const std::vector<std::vector<int>>& graph, const std::vector<bool>& hasApple, int node, int parent) {
        int total = 0;
        for (int child : graph[node]) {
            if (child == parent) continue;
            int inside = time(graph, hasApple, child, node);
            if (inside > 0 || hasApple[child]) total += inside + 2;
        }
        return total;
    }
};
