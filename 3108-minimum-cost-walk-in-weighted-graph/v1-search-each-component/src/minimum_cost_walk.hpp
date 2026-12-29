#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "container_utils.hpp"

class MinimumCostWalk {
public:
    std::vector<int> minimumCost(int n, const std::vector<std::vector<int>>& edges,
                                 const std::vector<std::vector<int>>& query) {
        std::vector<std::vector<std::vector<int>>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back({e[1], e[2]});
            next[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> label(n, -1);
        std::vector<int> cost;
        for (int start = 0; start < n; ++start) {
            if (label[start] >= 0) continue;
            int id = std::ssize(cost), all = -1;
            label[start] = id;
            std::queue<int> queue;
            queue.push(start);
            while (!queue.empty()) {
                for (const std::vector<int>& e : next[takeFront(queue)]) {
                    all &= e[1];
                    if (label[e[0]] >= 0) continue;
                    label[e[0]] = id;
                    queue.push(e[0]);
                }
            }
            cost.push_back(all);
        }
        std::vector<int> out(query.size());
        for (int i = 0; i < std::ssize(out); ++i)
            out[i] = label[query[i][0]] == label[query[i][1]] ? cost[label[query[i][0]]] : -1;
        return out;
    }
};
