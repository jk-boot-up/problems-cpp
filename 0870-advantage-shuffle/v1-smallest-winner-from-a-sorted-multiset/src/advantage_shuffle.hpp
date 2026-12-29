#pragma once

#include <set>
#include <vector>

class AdvantageShuffle {
public:
    std::vector<int> advantageCount(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::multiset<int> own(nums1.begin(), nums1.end());
        std::vector<int> out;
        for (int rival : nums2) {
            auto x = own.upper_bound(rival);      // the smallest value that beats the rival
            if (x == own.end()) x = own.begin();  // nothing does: give up the smallest one
            out.push_back(*x);
            own.erase(x);
        }
        return out;
    }
};
