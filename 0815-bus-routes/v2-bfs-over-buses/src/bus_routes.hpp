#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "container_utils.hpp"
#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class BusRoutes {
public:
    int numBusesToDestination(const std::vector<std::vector<int>>& routes, int source, int target) {
        if (source == target) return 0;
        MyHashMap<int, std::vector<int>> busesAt;
        for (int b = 0; b < std::ssize(routes); ++b)
            for (int stop : routes[b]) busesAt[stop].push_back(b);
        std::vector<bool> used(routes.size());
        MyHashSet<int> seen;
        std::queue<int> queue;
        queue.push(source);
        seen.insert(source);
        for (int buses = 1; !queue.empty(); ++buses) {
            for (int k = std::ssize(queue); k > 0; --k) {
                for (int b : busesAt.getOrDefault(takeFront(queue), {})) {
                    if (used[b]) continue;
                    used[b] = true;
                    for (int stop : routes[b]) {
                        if (stop == target) return buses;
                        if (seen.insert(stop)) queue.push(stop);
                    }
                }
            }
        }
        return -1;
    }
};
