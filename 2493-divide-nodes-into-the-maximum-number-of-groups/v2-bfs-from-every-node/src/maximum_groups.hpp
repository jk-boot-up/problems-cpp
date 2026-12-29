#pragma once

#include <algorithm>
#include <numeric>
#include <queue>
#include <vector>

class MaximumGroups {
public:
    int magnificentSets(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(n + 1);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> best(n + 1);  // by smallest node of the component
        for (int start = 1; start <= n; ++start) {
            std::vector<int> level(n + 1);
            level[start] = 1;
            int smallest = start, last = 1;
            std::queue<int> queue;
            queue.push(start);
            while (!queue.empty()) {
                int node = queue.front();
                queue.pop();
                smallest = std::min(smallest, node);
                last = level[node];
                for (int to : next[node]) {
                    if (level[to] == level[node]) return -1;
                    if (level[to] > 0) continue;
                    level[to] = level[node] + 1;
                    queue.push(to);
                }
            }
            best[smallest] = std::max(best[smallest], last);
        }
        return std::accumulate(best.begin(), best.end(), 0);
    }
};
