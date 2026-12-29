#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MostProfitablePath {
    std::vector<int> parent;
    std::vector<int> depth;

public:
    int mostProfitablePath(const std::vector<std::vector<int>>& edges, int bob, const std::vector<int>& amount) {
        int n = std::ssize(amount), best = INT_MIN;
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        parent = std::vector<int>(n);
        depth = std::vector<int>(n);
        explore(next, 0, -1);
        std::vector<int> bobTime(n, n);
        for (int node = bob, t = 0; node >= 0; node = parent[node]) bobTime[node] = t++;
        for (int leaf = 1; leaf < n; ++leaf) {
            if (std::ssize(next[leaf]) > 1) continue;
            int income = 0;
            for (int node = leaf; node >= 0; node = parent[node]) {
                if (depth[node] < bobTime[node]) income += amount[node];
                else if (depth[node] == bobTime[node]) income += amount[node] / 2;
            }
            best = std::max(best, income);
        }
        return best;
    }

private:
    void explore(const std::vector<std::vector<int>>& next, int node, int from) {
        parent[node] = from;
        if (from >= 0) depth[node] = depth[from] + 1;
        for (int to : next[node])
            if (to != from) explore(next, to, node);
    }
};
