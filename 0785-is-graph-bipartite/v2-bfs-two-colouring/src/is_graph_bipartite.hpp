#pragma once

#include <iterator>
#include <queue>
#include <vector>

class IsGraphBipartite {
public:
    bool isBipartite(const std::vector<std::vector<int>>& graph) {
        int n = std::ssize(graph);
        std::vector<int> color(n);  // 0 = uncoloured, 1 / -1 = the two sides
        for (int s = 0; s < n; ++s) {
            if (color[s] != 0) continue;
            color[s] = 1;
            std::queue<int> queue;
            queue.push(s);
            while (!queue.empty()) {
                int u = queue.front();
                queue.pop();
                for (int v : graph[u]) {
                    if (color[v] == color[u]) return false;
                    if (color[v] == 0) {
                        color[v] = -color[u];
                        queue.push(v);
                    }
                }
            }
        }
        return true;
    }
};
