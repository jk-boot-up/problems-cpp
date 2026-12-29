#pragma once

#include <vector>

class CarPooling {
public:
    bool carPooling(const std::vector<std::vector<int>>& trips, int capacity) {
        std::vector<int> change(1001);
        for (const std::vector<int>& t : trips) {
            change[t[1]] += t[0];
            change[t[2]] -= t[0];
        }
        int load = 0;
        for (int c : change)
            if ((load += c) > capacity) return false;
        return true;
    }
};
