#pragma once

#include <algorithm>
#include <vector>

class IntersectionOfTwoArrays {
public:
    std::vector<int> intersection(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> out;
        for (int x : nums1)
            if (!contains(out, x) && contains(nums2, x)) out.push_back(x);
        return out;
    }

private:
    bool contains(const std::vector<int>& a, int x) { return std::find(a.begin(), a.end(), x) != a.end(); }
};
