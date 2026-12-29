#pragma once

#include <iterator>
#include <vector>

class GasStation {
public:
    int canCompleteCircuit(const std::vector<int>& gas, const std::vector<int>& cost) {
        int total = 0, tank = 0, start = 0;
        for (int i = 0; i < std::ssize(gas); ++i) {
            int diff = gas[i] - cost[i];
            total += diff;
            tank += diff;
            if (tank < 0) {
                start = i + 1;
                tank = 0;
            }
        }
        return total >= 0 ? start : -1;
    }
};
