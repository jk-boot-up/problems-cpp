#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class KthProduct {
public:
    long long kthSmallestProduct(const std::vector<int>& nums1, const std::vector<int>& nums2, long long k) {
        long long lo = -10'000'000'000LL, hi = 10'000'000'000LL;
        while (lo < hi) {
            long long v = std::midpoint(lo, hi);
            if (count(nums1, nums2, v) >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }

private:
    long long count(const std::vector<int>& nums1, const std::vector<int>& nums2, long long v) {
        long long total = 0;
        for (long long a : nums1) {
            int lo = 0, hi = std::ssize(nums2);  // first index where "product <= v" changes
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if ((a * nums2[mid] <= v) == (a >= 0)) lo = mid + 1;
                else hi = mid;
            }
            total += a >= 0 ? lo : static_cast<int>(nums2.size()) - lo;
        }
        return total;
    }
};
