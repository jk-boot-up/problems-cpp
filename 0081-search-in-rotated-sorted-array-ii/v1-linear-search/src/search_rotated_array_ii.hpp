#pragma once

#include <vector>

class SearchRotatedArrayII {
public:
    bool search(const std::vector<int>& nums, int target) {
        for (int x : nums)
            if (x == target) return true;
        return false;
    }
};
