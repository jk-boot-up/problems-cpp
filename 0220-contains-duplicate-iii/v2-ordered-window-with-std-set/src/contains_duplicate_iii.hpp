#pragma once

#include <iterator>
#include <set>
#include <vector>

class ContainsDuplicateIII {
public:
    bool containsNearbyAlmostDuplicate(const std::vector<int>& nums, int indexDiff, int valueDiff) {
        std::set<long long> window;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long v = nums[i];
            auto c = window.lower_bound(v - valueDiff);
            if (c != window.end() && *c <= v + valueDiff) return true;
            window.insert(v);
            if (i >= indexDiff) window.erase(nums[i - indexDiff]);
        }
        return false;
    }
};
