#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CarFleet {
public:
    int carFleet(int target, const std::vector<int>& position, const std::vector<int>& speed) {
        int n = std::ssize(position);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return position[b] < position[a]; });
        int fleets = 0;
        double slowest = 0;
        for (int i : order) {
            double time = static_cast<double>(target - position[i]) / speed[i];
            if (time > slowest) {
                ++fleets;
                slowest = time;
            }
        }
        return fleets;
    }
};
