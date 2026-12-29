#pragma once

#include <algorithm>
#include <vector>

class DeleteAndEarn {
public:
    int deleteAndEarn(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> points(max + 1);
        for (int x : nums) points[x] += x;
        int skip = 0, best = 0;  // best without the previous value, best overall
        for (int p : points) {
            int take = skip + p;
            skip = best;
            best = std::max(best, take);
        }
        return best;
    }
};
