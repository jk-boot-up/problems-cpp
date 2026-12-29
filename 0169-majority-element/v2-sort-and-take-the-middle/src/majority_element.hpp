#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MajorityElement {
public:
    int majorityElement(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        return sorted[std::ssize(sorted) / 2];
    }
};
