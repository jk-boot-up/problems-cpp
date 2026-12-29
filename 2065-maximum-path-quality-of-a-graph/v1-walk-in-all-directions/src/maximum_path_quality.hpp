#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumPathQuality {
    std::vector<std::vector<std::vector<int>>> graph;
    int best = 0;

public:
    int maximalPathQuality(const std::vector<int>& values, const std::vector<std::vector<int>>& edges, int maxTime) {
        graph = {};
        best = 0;
        for (int i = 0; i < std::ssize(values); ++i) graph.emplace_back();
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> valuesCopy = values;
        walk(valuesCopy, 0, maxTime, 0);
        return best;
    }

private:
    void walk(std::vector<int>& values, int u, int left, int quality) {
        int value = values[u];
        values[u] = 0;  // the value counts only once
        quality += value;
        if (u == 0) best = std::max(best, quality);
        for (const std::vector<int>& e : graph[u])
            if (e[1] <= left) walk(values, e[0], left - e[1], quality);
        values[u] = value;
    }
};
