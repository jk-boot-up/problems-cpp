#pragma once

#include <set>
#include <vector>

class RemoveDuplicates {
public:
    int removeDuplicates(std::vector<int>& nums) {
        std::set<int> unique;
        for (int x : nums) unique.insert(x);
        int k = 0;
        for (int x : unique) nums[k++] = x;
        return k;
    }
};
