#pragma once

#include <iterator>
#include <queue>
#include <vector>

class RefuelingStops {
public:
    int minRefuelStops(int target, int startFuel, const std::vector<std::vector<int>>& stations) {
        std::priority_queue<int> passed;
        long long reach = startFuel;
        int stops = 0, i = 0;
        while (reach < target) {
            while (i < std::ssize(stations) && stations[i][0] <= reach) passed.push(stations[i++][1]);
            if (passed.empty()) return -1;
            reach += passed.top();
            passed.pop();
            ++stops;
        }
        return stops;
    }
};
