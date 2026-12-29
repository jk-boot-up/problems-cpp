#pragma once

#include <algorithm>
#include <vector>

class SquarePattern {
public:
    int maximumLength(const std::vector<int>& nums) {
        int best = 0;
        for (int start : nums) {
            if (start == 1) {
                int ones = count(nums, 1);
                best = std::max(best, ones % 2 == 1 ? ones : ones - 1);
                continue;
            }
            int length = 0, copies;
            long long x = start;
            for (; (copies = count(nums, x)) >= 2; x *= x) length += 2;
            best = std::max(best, copies == 1 ? length + 1 : length - 1);
        }
        return best;
    }

private:
    int count(const std::vector<int>& nums, long long x) {
        int copies = 0;
        for (int y : nums)
            if (x == y) ++copies;
        return copies;
    }
};
