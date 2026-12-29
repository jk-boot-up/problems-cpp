#pragma once

#include <iterator>
#include <vector>

class EventualSafeStates {
public:
    std::vector<int> eventualSafeNodes(const std::vector<std::vector<int>>& graph) {
        std::vector<int> color(graph.size());  // 0 new, 1 on the path or unsafe, 2 safe
        std::vector<int> out;
        for (int i = 0; i < std::ssize(graph); ++i)
            if (safe(graph, i, color)) out.push_back(i);
        return out;
    }

private:
    bool safe(const std::vector<std::vector<int>>& graph, int u, std::vector<int>& color) {
        if (color[u] > 0) return color[u] == 2;
        color[u] = 1;
        for (int v : graph[u])
            if (!safe(graph, v, color)) return false;
        color[u] = 2;
        return true;
    }
};
