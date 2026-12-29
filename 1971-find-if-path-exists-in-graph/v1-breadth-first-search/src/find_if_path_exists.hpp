#pragma once

#include <queue>
#include <vector>

#include "container_utils.hpp"

class FindIfPathExists {
public:
    bool validPath(int n, const std::vector<std::vector<int>>& edges, int source, int destination) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        std::vector<bool> seen(n);
        seen[source] = true;
        std::queue<int> queue;
        queue.push(source);
        while (!queue.empty() && !seen[destination]) {
            for (int next : graph[takeFront(queue)]) {
                if (seen[next]) continue;
                seen[next] = true;
                queue.push(next);
            }
        }
        return seen[destination];
    }
};
