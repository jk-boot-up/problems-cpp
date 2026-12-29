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
        for (int s = 0; s < n; ++s) {
            std::vector<int> dist(n);
            std::vector<int> parent(n);
            std::fill(dist.begin(), dist.end(), -1);
            dist[s] = 0;
            parent[s] = -1;
            std::queue<int> queue;
            queue.push(s);
            while (!queue.empty()) {
                int u = queue.front();
                queue.pop();
                for (int v : graph[u]) {
                    if (dist[v] < 0) {
                        dist[v] = dist[u] + 1;
                        parent[v] = u;
                        queue.push(v);
                    } else if (v != parent[u]) best = std::min(best, dist[u] + dist[v] + 1);
                }
            }
        }
        return best == INT_MAX ? -1 : best;
    }
};
