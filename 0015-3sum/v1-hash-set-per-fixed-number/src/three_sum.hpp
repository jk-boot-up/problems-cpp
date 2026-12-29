#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class ThreeSum {
public:
    std::vector<std::vector<int>> threeSum(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        MyHashSet<std::vector<int>> found;
        for (int i = 0; i < std::ssize(a) - 2; ++i) {
            MyHashSet<int> seen;
            for (int j = i + 1; j < std::ssize(a); ++j) {
                int need = -a[i] - a[j];
                if (seen.contains(need)) {
                    found.insert({a[i], need, a[j]});
                }
                seen.insert(a[j]);
            }
        }
        return {found.begin(), found.end()};
    }
};
