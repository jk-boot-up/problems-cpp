#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class SumAfterNegations {
public:
    int largestSumAfterKNegations(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        for (int i = 0; i < std::ssize(a) && k > 0 && a[i] < 0; ++i, --k) a[i] = -a[i];
        int sum = 0, smallest = INT_MAX;
        for (int x : a) {
            sum += x;
            smallest = std::min(smallest, x < 0 ? -x : x);
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
};
