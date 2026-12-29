#pragma once

#include <vector>

class RearrangeBySign {
public:
    std::vector<int> rearrangeArray(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        int positive = 0, negative = 1;
        for (int x : nums) {
            if (x > 0) {
                out[positive] = x;
                positive += 2;
            } else {
                out[negative] = x;
                negative += 2;
            }
        }
        return out;
    }
};
