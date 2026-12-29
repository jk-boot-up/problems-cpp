#pragma once

#include <climits>
#include <utility>
#include <vector>

class CheapestFlights {
public:
    int findCheapestPrice(int n, const std::vector<std::vector<int>>& flights, int src, int dst, int k) {
        int inf = INT_MAX;
        std::vector<int> cost(n, inf);
        cost[src] = 0;
        for (int round = 0; round <= k; ++round) {
            std::vector<int> next = cost;
            for (const std::vector<int>& f : flights) {
                if (cost[f[0]] != inf && cost[f[0]] + f[2] < next[f[1]]) next[f[1]] = cost[f[0]] + f[2];
            }
            cost = std::move(next);
        }
        return cost[dst] == inf ? -1 : cost[dst];
    }
};
