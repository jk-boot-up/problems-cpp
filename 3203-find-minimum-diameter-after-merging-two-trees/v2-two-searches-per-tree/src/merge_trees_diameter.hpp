#pragma once

#include <algorithm>
#include <queue>
#include <vector>

class MergeTreesDiameter {
public:
    int minimumDiameterAfterMerge(const std::vector<std::vector<int>>& edges1,
                                  const std::vector<std::vector<int>>& edges2) {
        int a = diameter(edges1), b = diameter(edges2);
        return std::max(std::max(a, b), (a + 1) / 2 + (b + 1) / 2 + 1);
    }

private:
    int diameter(const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(edges.size() + 1);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> end = farthest(next, 0);
        return farthest(next, end[0])[1];
    }

    std::vector<int> farthest(const std::vector<std::vector<int>>& next, int start) {
        std::vector<int> distance(next.size(), -1);
        distance[start] = 0;
        std::queue<int> queue;
        queue.push(start);
        int node = start;
        while (!queue.empty()) {
            node = queue.front();
            queue.pop();
            for (int to : next[node]) {
                if (distance[to] >= 0) continue;
                distance[to] = distance[node] + 1;
                queue.push(to);
            }
        }
        return {node, distance[node]};
    }
};
