#pragma once

#include <iterator>
#include <vector>

class CommonElements {
public:
    std::vector<int> findIntersectionValues(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        return {found(nums1, nums2), found(nums2, nums1)};
    }

private:
    int found(const std::vector<int>& a, const std::vector<int>& b) {
        int count = 0;
        for (int x : a) {
            int i = 0;
            while (i < std::ssize(b) && b[i] != x) ++i;
            if (i < std::ssize(b)) ++count;
        }
        return count;
    }
};
