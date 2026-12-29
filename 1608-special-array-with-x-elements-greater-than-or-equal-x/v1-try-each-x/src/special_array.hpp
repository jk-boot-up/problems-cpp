#pragma once

#include <iterator>
#include <vector>

class SpecialArray {
public:
    int specialArray(const std::vector<int>& nums) {
        for (int x = 1; x <= std::ssize(nums); ++x) {
            int atLeast = 0;
            for (int v : nums)
                if (v >= x) ++atLeast;
            if (atLeast == x) return x;
        }
        return -1;
    }
};
