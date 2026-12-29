#pragma once

#include <queue>
#include <vector>

class CollectApples {
public:
    int minTime(int n, const std::vector<std::vector<int>>& edges, const std::vector<bool>& hasApple) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        std::vector<int> parent(n);
        std::queue<int> queue;
        queue.push(0);
        while (!queue.empty()) {
            int u = queue.front();
            queue.pop();
            for (int v : graph[u]) {
                if (v == parent[u]) continue;
                parent[v] = u;
                queue.push(v);
            }
        }
        std::vector<bool> marked(n);
        marked[0] = true;
        int time = 0;
        for (int i = 0; i < n; ++i) {
            if (!hasApple[i]) continue;
            for (int u = i; !marked[u]; u = parent[u]) {
                marked[u] = true;
                time += 2;
            }
        }
        return time;
    }
};
