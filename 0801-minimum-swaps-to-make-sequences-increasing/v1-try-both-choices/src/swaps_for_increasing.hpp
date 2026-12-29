#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SwapsForIncreasing {
public:
    int minSwap(const std::vector<int>& nums1, const std::vector<int>& nums2) { return from(nums1, nums2, 0, -1, -1); }

private:
    int from(const std::vector<int>& a, const std::vector<int>& b, int i, int lastA, int lastB) {
        if (i == std::ssize(a)) return 0;
        int best = std::ssize(a) + 1;
        if (a[i] > lastA && b[i] > lastB) best = from(a, b, i + 1, a[i], b[i]);
        if (b[i] > lastA && a[i] > lastB) best = std::min(best, 1 + from(a, b, i + 1, b[i], a[i]));
        return best;
    }
};
