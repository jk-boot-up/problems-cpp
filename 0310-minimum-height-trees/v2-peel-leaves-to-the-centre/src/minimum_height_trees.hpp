#pragma once

#include <iterator>
#include <utility>
#include <vector>

class MinimumHeightTrees {
public:
    std::vector<int> findMinHeightTrees(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> adj(n);
        std::vector<int> degree(n);
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
            ++degree[e[0]];
            ++degree[e[1]];
        }
        std::vector<int> leaves;
        for (int i = 0; i < n; ++i)
            if (degree[i] <= 1) leaves.push_back(i);
        for (int left = n; left > 2;) {
            left -= std::ssize(leaves);
            std::vector<int> next;
            for (int x : leaves)
                for (int y : adj[x])
                    if (--degree[y] == 1) next.push_back(y);
            leaves = std::move(next);
        }
        return leaves;
    }
};
