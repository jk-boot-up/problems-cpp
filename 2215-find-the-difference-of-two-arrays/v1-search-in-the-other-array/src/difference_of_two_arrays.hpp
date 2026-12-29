#pragma once

#include <algorithm>
#include <vector>

class DifferenceOfTwoArrays {
public:
    std::vector<std::vector<int>> findDifference(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        return {onlyIn(nums1, nums2), onlyIn(nums2, nums1)};
    }

private:
    std::vector<int> onlyIn(const std::vector<int>& a, const std::vector<int>& b) {
        std::vector<int> out;
        for (int x : a) {
            bool found = std::find(out.begin(), out.end(), x) != out.end();
            for (int y : b)
                if (y == x) found = true;
            if (!found) out.push_back(x);
        }
        return out;
    }
};
