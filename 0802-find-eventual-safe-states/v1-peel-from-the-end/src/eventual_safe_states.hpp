#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "container_utils.hpp"

class EventualSafeStates {
public:
    std::vector<int> eventualSafeNodes(const std::vector<std::vector<int>>& graph) {
        int n = std::ssize(graph);
        std::vector<std::vector<int>> before(n);
        std::vector<int> open(n);
        std::queue<int> safe;
        for (int i = 0; i < n; ++i) {
            open[i] = std::ssize(graph[i]);
            for (int j : graph[i]) before[j].push_back(i);
            if (open[i] == 0) safe.push(i);
        }
        while (!safe.empty())
            for (int i : before[takeFront(safe)])
                if (--open[i] == 0) safe.push(i);
        std::vector<int> out;
        for (int i = 0; i < n; ++i)
            if (open[i] == 0) out.push_back(i);
        return out;
    }
};
