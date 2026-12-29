#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class AllPathsSourceTarget {
public:
    std::vector<std::vector<int>> allPathsSourceTarget(const std::vector<std::vector<int>>& graph) {
        std::vector<std::vector<int>> out;
        std::queue<std::vector<int>> queue;
        queue.push({0});
        while (!queue.empty()) {
            std::vector<int> path = std::move(queue.front());
            queue.pop();
            int last = path.back();
            if (last == std::ssize(graph) - 1) out.push_back(path);
            for (int next : graph[last]) {
                std::vector<int> longer = path;
                longer.push_back(next);
                queue.push(std::move(longer));
            }
        }
        return out;
    }
};
