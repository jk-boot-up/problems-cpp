#pragma once

#include <iterator>
#include <vector>

class RearrangeBySign {
public:
    std::vector<int> rearrangeArray(const std::vector<int>& nums) {
        std::vector<int> positive;
        std::vector<int> negative;
        for (int x : nums) (x > 0 ? positive : negative).push_back(x);
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(positive); ++i) {
            out[2 * i] = positive[i];
            out[2 * i + 1] = negative[i];
        }
        return out;
    }
};
