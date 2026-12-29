#pragma once

#include <iterator>
#include <vector>

class GasStation {
public:
    int canCompleteCircuit(const std::vector<int>& gas, const std::vector<int>& cost) {
        int n = std::ssize(gas);
        for (int start = 0; start < n; ++start) {
            int tank = 0, legs = 0;
            while (legs < n) {
                int i = (start + legs) % n;
                tank += gas[i] - cost[i];
                if (tank < 0) break;
                ++legs;
            }
            if (legs == n) return start;
        }
        return -1;
    }
};
