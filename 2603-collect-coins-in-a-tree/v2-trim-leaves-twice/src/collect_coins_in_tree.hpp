#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class CollectCoinsInTree {
public:
    int collectTheCoins(const std::vector<int>& coins, const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(coins), left = n - 1;
        std::vector<std::vector<int>> adj(n);
        std::vector<int> degree(n);
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
            ++degree[e[0]];
            ++degree[e[1]];
        }
        std::queue<int> leaves;
        for (int i = 0; i < n; ++i)
            if (degree[i] == 1 && coins[i] == 0) leaves.push(i);
        while (!leaves.empty()) {
            // branches without coins
            int x = leaves.front();
            leaves.pop();
            if (degree[x] == 0) continue;
            degree[x] = 0;
            --left;
            for (int y : adj[x])
                if (degree[y] > 0 && --degree[y] == 1 && coins[y] == 0) leaves.push(y);
        }
        for (int round = 0; round < 2; ++round) {
            // coins can be reached from two steps away
            std::vector<int> layer;
            for (int i = 0; i < n; ++i)
                if (degree[i] == 1) layer.push_back(i);
            for (int x : layer) {
                if (degree[x] == 0) continue;
                degree[x] = 0;
                --left;
                for (int y : adj[x])
                    if (degree[y] > 0) --degree[y];
            }
        }
        return std::max(0, left) * 2;
    }
};
