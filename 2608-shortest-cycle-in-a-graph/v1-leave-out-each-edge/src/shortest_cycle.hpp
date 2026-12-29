#pragma once

#include <algorithm>
#include <climits>
#include <queue>
#include <vector>

class ShortestCycle {
public:
    int findShortestCycle(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        int best = INT_MAX;
        for (const std::vector<int>& e : edges) {
            int way = distance(graph, e[0], e[1]);
            if (way > 0) best = std::min(best, way + 1);
        }
        return best == INT_MAX ? -1 : best;
    }

private:
    int distance(const std::vector<std::vector<int>>& graph, int a, int b) {
        std::vector<int> dist(graph.size(), -1);
        dist[a] = 0;
        std::queue<int> queue;
        queue.push(a);
        while (!queue.empty()) {
            int u = queue.front();
            queue.pop();
            for (int v : graph[u]) {
                if (dist[v] >= 0 || (u == a && v == b)) continue;  // the edge itself is not allowed
                dist[v] = dist[u] + 1;
                queue.push(v);
            }
        }
        return dist[b];
    }
};
