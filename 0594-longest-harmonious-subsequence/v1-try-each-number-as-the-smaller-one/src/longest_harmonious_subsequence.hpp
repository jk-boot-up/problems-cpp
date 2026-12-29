#pragma once

#include <algorithm>
#include <vector>

class LongestHarmoniousSubsequence {
public:
    int findLHS(const std::vector<int>& nums) {
        int best = 0;
        for (int x : nums) {
            int same = 0, larger = 0;
            for (int y : nums) {
                if (y == x) ++same;
                else if (y - 1 == x) ++larger;
            }
            if (larger > 0) best = std::max(best, same + larger);
        }
        return best;
    }
};
