#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SmallestArrayBySwapping {
public:
    std::vector<int> lexicographicallySmallestArray(const std::vector<int>& nums, int limit) {
        int n = std::ssize(nums);
        std::vector<int> byValue(n);
        for (int i = 0; i < n; ++i) byValue[i] = i;
        std::stable_sort(byValue.begin(), byValue.end(), [&](int a, int b) { return nums[a] < nums[b]; });
        std::vector<int> out(n);
        for (int from = 0, to; from < n; from = to) {
            to = from + 1;
            while (to < n && nums[byValue[to]] - nums[byValue[to - 1]] <= limit) ++to;
            std::vector<int> places = std::vector<int>(byValue.begin() + from, byValue.begin() + to);
            std::sort(places.begin(), places.end());
            for (int k = from; k < to; ++k) out[places[k - from]] = nums[byValue[k]];
        }
        return out;
    }
};
