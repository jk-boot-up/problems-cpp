#pragma once

#include <iterator>
#include <vector>

class SortedAndRotated {
public:
    bool check(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        for (int start = 0; start < n; ++start) {
            int i = 1;
            while (i < n && nums[(start + i - 1) % n] <= nums[(start + i) % n]) ++i;
            if (i == n) return true;
        }
        return false;
    }
};
