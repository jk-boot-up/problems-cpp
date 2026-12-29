#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ArrayPartition {
public:
    int arrayPairSum(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int sum = 0;
        for (int i = 0; i < std::ssize(a); i += 2) sum += a[i];
        return sum;
    }
};
