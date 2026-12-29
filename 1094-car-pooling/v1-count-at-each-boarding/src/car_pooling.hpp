#pragma once

#include <vector>

class CarPooling {
public:
    bool carPooling(const std::vector<std::vector<int>>& trips, int capacity) {
        for (const std::vector<int>& now : trips) {
            int passengers = 0;
            for (const std::vector<int>& trip : trips)
                if (trip[1] <= now[1] && now[1] < trip[2]) passengers += trip[0];
            if (passengers > capacity) return false;
        }
        return true;
    }
};
