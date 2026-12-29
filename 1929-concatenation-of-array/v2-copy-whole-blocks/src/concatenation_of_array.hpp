#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ConcatenationOfArray {
public:
    std::vector<int> getConcatenation(const std::vector<int>& nums) {
        std::vector<int> out(2 * nums.size());
        std::copy(nums.begin(), nums.end(), out.begin());
        std::copy(nums.begin(), nums.end(), out.begin() + std::ssize(nums));
        return out;
    }
};
