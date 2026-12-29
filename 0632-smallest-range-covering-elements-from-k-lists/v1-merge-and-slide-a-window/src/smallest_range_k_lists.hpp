#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class SmallestRangeKLists {
public:
    std::vector<int> smallestRange(const std::vector<std::vector<int>>& nums) {
        std::vector<std::pair<int, int>> all;  // value, index of its list
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int x : nums[i]) all.emplace_back(x, i);
        }
        std::sort(all.begin(), all.end());
        std::vector<int> count(nums.size()), best;
        int left = 0, missing = std::ssize(nums);
        for (const auto& [value, list] : all) {
            if (count[list]++ == 0) --missing;
            while (missing == 0) {
                const auto& [first, firstList] = all[left++];
                if (best.empty() || value - first < best[1] - best[0]) best = {first, value};
                if (--count[firstList] == 0) ++missing;
            }
        }
        return best;
    }
};
