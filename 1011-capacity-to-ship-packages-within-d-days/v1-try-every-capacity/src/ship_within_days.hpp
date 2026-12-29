#pragma once

#include <algorithm>
#include <vector>

class ShipWithinDays {
public:
    int shipWithinDays(const std::vector<int>& weights, int days) {
        int capacity = 0;
        for (int w : weights) capacity = std::max(capacity, w);
        while (true) {
            int used = 1, load = 0;
            for (int w : weights) {
                if (load + w > capacity) {
                    ++used;
                    load = 0;
                }
                load += w;
            }
            if (used <= days) return capacity;
            ++capacity;
        }
    }
};
