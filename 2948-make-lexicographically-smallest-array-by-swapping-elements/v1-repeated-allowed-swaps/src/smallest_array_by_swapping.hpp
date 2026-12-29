#pragma once

#include <iterator>
#include <utility>
#include <vector>

class SmallestArrayBySwapping {
public:
    std::vector<int> lexicographicallySmallestArray(const std::vector<int>& nums, int limit) {
        std::vector<int> a = nums;
        for (bool changed = true; changed;) {
            changed = false;
            for (int i = 0; i < std::ssize(a); ++i) {
                for (int j = i + 1; j < std::ssize(a); ++j) {
                    if (a[i] <= a[j] || a[i] - a[j] > limit) continue;
                    std::swap(a[i], a[j]);
                    changed = true;
                }
            }
        }
        return a;
    }
};
