#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class BusRoutes {
public:
    int numBusesToDestination(const std::vector<std::vector<int>>& routes, int source, int target) {
        int far = std::ssize(routes) + 1;
        MyHashMap<int, int> cost;
        cost[source] = 0;
        for (bool changed = true; changed;) {
            changed = false;
            for (const std::vector<int>& route : routes) {
                int best = far;
                for (int stop : route) best = std::min(best, cost.getOrDefault(stop, far));
                for (int stop : route) {
                    if (best + 1 < cost.getOrDefault(stop, far)) {
                        cost[stop] = best + 1;
                        changed = true;
                    }
                }
            }
        }
        return cost.getOrDefault(target, -1);
    }
};
