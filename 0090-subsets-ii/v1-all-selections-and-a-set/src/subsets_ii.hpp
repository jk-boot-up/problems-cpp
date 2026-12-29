#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class SubsetsII {
public:
    std::vector<std::vector<int>> subsetsWithDup(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int n = std::ssize(nums);
        MyHashSet<std::vector<int>> seen;
        std::vector<std::vector<int>> out;
        for (int mask = 0; mask < 1 << n; ++mask) {
            std::vector<int> subset;
            for (int i = 0; i < n; ++i)
                if (mask >> i & 1) subset.push_back(nums[i]);
            if (seen.insert(subset)) out.push_back(subset);
        }
        std::sort(out.begin(), out.end());  // vectors are compared number by number
        return out;
    }
};
