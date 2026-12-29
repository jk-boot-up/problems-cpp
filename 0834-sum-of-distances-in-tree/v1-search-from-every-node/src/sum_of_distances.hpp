#pragma once

#include <queue>
#include <vector>

class SumOfDistances {
public:
    std::vector<int> sumOfDistancesInTree(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> answer(n);
        for (int start = 0; start < n; ++start) {
            std::vector<int> distance(n, -1);
            distance[start] = 0;
            std::queue<int> queue;
            queue.push(start);
            while (!queue.empty()) {
                int node = queue.front();
                queue.pop();
                answer[start] += distance[node];
                for (int to : next[node]) {
                    if (distance[to] >= 0) continue;
                    distance[to] = distance[node] + 1;
                    queue.push(to);
                }
            }
        }
        return answer;
    }
};
