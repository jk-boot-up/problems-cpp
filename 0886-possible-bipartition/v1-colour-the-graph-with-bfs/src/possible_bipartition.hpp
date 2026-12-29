#pragma once

#include <queue>
#include <vector>

class PossibleBipartition {
public:
    bool possibleBipartition(int n, const std::vector<std::vector<int>>& dislikes) {
        std::vector<std::vector<int>> adj(n + 1);
        for (const std::vector<int>& d : dislikes) {
            adj[d[0]].push_back(d[1]);
            adj[d[1]].push_back(d[0]);
        }
        std::vector<int> color(n + 1);
        std::queue<int> queue;
        for (int i = 1; i <= n; ++i) {
            if (color[i] != 0) continue;
            color[i] = 1;
            queue.push(i);
            while (!queue.empty()) {
                int x = queue.front();
                queue.pop();
                for (int y : adj[x]) {
                    if (color[y] == color[x]) return false;
                    if (color[y] == 0) {
                        color[y] = -color[x];
                        queue.push(y);
                    }
                }
            }
        }
        return true;
    }
};
