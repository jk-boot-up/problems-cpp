#pragma once

#include <iterator>
#include <vector>

class AlmostMissing {
public:
    int largestInteger(const std::vector<int>& nums, int k) {
        std::vector<int> windows(51);
        std::vector<int> last(51);
        for (int start = 0; start + k <= std::ssize(nums); ++start) {
            for (int i = start; i < start + k; ++i) {
                if (last[nums[i]] == start + 1) continue;  // already counted in this window
                last[nums[i]] = start + 1;
                ++windows[nums[i]];
            }
        }
        int best = 50;
        while (best >= 0 && windows[best] != 1) --best;
        return best;
    }
};
