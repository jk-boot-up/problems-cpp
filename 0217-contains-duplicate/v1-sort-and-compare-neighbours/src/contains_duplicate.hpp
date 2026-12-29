#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ContainsDuplicate {
public:
    bool containsDuplicate(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        for (int i = 1; i < std::ssize(a); ++i) {
            if (a[i] == a[i - 1]) return true;
        }
        return false;
    }
};
