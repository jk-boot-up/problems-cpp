#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestDifferentPath {
public:
    int longestPath(const std::vector<int>& parent, const std::string& s) {
        int n = std::ssize(parent), best = 1;
        std::vector<int> open(n);
        std::vector<int> chain(n);
        for (int i = 1; i < n; ++i) ++open[parent[i]];
        std::fill(chain.begin(), chain.end(), 1);
        for (int leaf = 0; leaf < n; ++leaf) {
            if (open[leaf] != 0) continue;
            for (int u = leaf; u > 0; u = parent[u]) {
                int p = parent[u];
                open[u] = -1;  // done
                if (s[u] != s[p]) {
                    best = std::max(best, chain[p] + chain[u]);
                    chain[p] = std::max(chain[p], chain[u] + 1);
                }
                if (--open[p] > 0) break;
            }
        }
        return best;
    }
};
