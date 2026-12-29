#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <queue>
#include <vector>

class MaximumPathQuality {
    std::vector<std::vector<std::vector<int>>> graph;
    std::vector<int> values;
    std::vector<int> home;
    std::vector<int> visits;
    int best = 0;

public:
    int maximalPathQuality(const std::vector<int>& values, const std::vector<std::vector<int>>& edges, int maxTime) {
        int n = std::ssize(values);
        this->values = values;
        graph = {};
        best = 0;
        for (int i = 0; i < n; ++i) graph.emplace_back();
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        home.assign(n, INT_MAX / 2);
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> top = queue.top();
            queue.pop();
            if (home[top[0]] <= top[1]) continue;
            home[top[0]] = top[1];
            for (const std::vector<int>& e : graph[top[0]]) queue.push({e[0], top[1] + e[1]});
        }
        visits = std::vector<int>(n);
        walk(0, maxTime, 0);
        return best;
    }

private:
    void walk(int u, int left, int quality) {
        if (visits[u]++ == 0) quality += values[u];
        best = std::max(best, quality);  // the way home always fits
        for (const std::vector<int>& e : graph[u])
            if (left - e[1] >= home[e[0]]) walk(e[0], left - e[1], quality);
        --visits[u];
    }
};
