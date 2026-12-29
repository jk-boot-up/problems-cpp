#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class FourSum {
public:
    std::vector<std::vector<int>> fourSum(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int n = std::ssize(a);
        MyHashSet<std::vector<int>> seen;
        std::vector<std::vector<int>> out;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                for (int k = j + 1; k < n; ++k)
                    for (int l = k + 1; l < n; ++l) {
                        if (static_cast<long long>(a[i]) + a[j] + a[k] + a[l] != target) continue;
                        std::vector<int> four = {a[i], a[j], a[k], a[l]};
                        if (seen.insert(four)) out.push_back(four);
                    }
        return out;
    }
};
