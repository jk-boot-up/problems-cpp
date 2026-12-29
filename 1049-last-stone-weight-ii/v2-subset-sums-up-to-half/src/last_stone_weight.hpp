#pragma once

#include <vector>

class LastStoneWeight {
public:
    int lastStoneWeightII(const std::vector<int>& stones) {
        int total = 0;
        for (int s : stones) total += s;
        std::vector<bool> reachable(total / 2 + 1);
        reachable[0] = true;
        for (int s : stones)
            for (int sum = total / 2; sum >= s; --sum) reachable[sum] = reachable[sum] || reachable[sum - s];
        int half = total / 2;
        while (!reachable[half]) --half;
        return total - 2 * half;
    }
};
