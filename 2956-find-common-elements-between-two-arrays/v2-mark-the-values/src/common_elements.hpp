#pragma once

#include <vector>

class CommonElements {
public:
    std::vector<int> findIntersectionValues(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<bool> in1(101);
        std::vector<bool> in2(101);
        for (int x : nums1) in1[x] = true;
        for (int x : nums2) in2[x] = true;
        int a = 0, b = 0;
        for (int x : nums1)
            if (in2[x]) ++a;
        for (int x : nums2)
            if (in1[x]) ++b;
        return {a, b};
    }
};
