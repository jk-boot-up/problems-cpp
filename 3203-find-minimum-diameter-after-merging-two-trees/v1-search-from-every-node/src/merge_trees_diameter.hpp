#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class MergeTreesDiameter {
public:
    int minimumDiameterAfterMerge(const std::vector<std::vector<int>>& edges1,
                                  const std::vector<std::vector<int>>& edges2) {
        std::vector<int> a = radiusAndDiameter(edges1);
        std::vector<int> b = radiusAndDiameter(edges2);
        return std::max(std::max(a[1], b[1]), a[0] + 1 + b[0]);
    }

private:
    std::vector<int> radiusAndDiameter(const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(edges) + 1, radius = n, diameter = 0;
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        for (int start = 0; start < n; ++start) {
            int far = 0;
            std::queue<std::vector<int>> queue;  // node, parent, distance
            queue.push({start, -1, 0});
            while (!queue.empty()) {
                std::vector<int> p = std::move(queue.front());
                queue.pop();
                far = p[2];
                for (int to : next[p[0]])
                    if (to != p[1]) queue.push({to, p[0], p[2] + 1});
            }
            radius = std::min(radius, far);
            diameter = std::max(diameter, far);
        }
        return {radius, diameter};
    }
};
