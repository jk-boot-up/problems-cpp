#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class CollectCoinsInTree {
    std::vector<std::vector<int>> adj;
    std::vector<int> coins;
    int walked = 0;

public:
    int collectTheCoins(const std::vector<int>& coins, const std::vector<std::vector<int>>& edges) {
        this->coins = coins;
        adj = {};
        for (int i = 0; i < std::ssize(coins); ++i) adj.emplace_back();
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
        }
        int best = INT_MAX;
        for (int root = 0; root < std::ssize(coins); ++root) {
            walked = 0;
            deepestCoin(root, -1);
            best = std::min(best, 2 * walked);
        }
        return best;
    }

private:
    /** Depth of the deepest coin below x (0 = x itself), or -1; counts the edges that must be walked. */
    int deepestCoin(int x, int parent) {
        int deepest = coins[x] == 1 ? 0 : -1;
        for (int y : adj[x]) {
            if (y == parent) continue;
            int d = deepestCoin(y, x);
            if (d >= 2) ++walked;
            if (d >= 0) deepest = std::max(deepest, d + 1);
        }
        return deepest;
    }
};
