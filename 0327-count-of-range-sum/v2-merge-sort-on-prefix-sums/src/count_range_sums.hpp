#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class CountRangeSums {
public:
    int countRangeSum(const std::vector<int>& nums, int lower, int upper) {
        std::vector<long long> prefix(nums.size() + 1);
        for (int i = 0; i < std::ssize(nums); ++i) prefix[i + 1] = prefix[i] + nums[i];
        std::vector<long long> buffer(prefix.size());
        return sort(prefix, buffer, 0, static_cast<int>(prefix.size()), lower, upper);
    }

private:
    int sort(std::vector<long long>& p, std::vector<long long>& buffer, int from, int to, int lower, int upper) {
        if (to - from < 2) return 0;
        int mid = std::midpoint(from, to);
        int count = sort(p, buffer, from, mid, lower, upper) + sort(p, buffer, mid, to, lower, upper);
        for (int i = from, lo = mid, hi = mid; i < mid; ++i) {
            while (lo < to && p[lo] - p[i] < lower) ++lo;
            while (hi < to && p[hi] - p[i] <= upper) ++hi;
            count += hi - lo;
        }
        for (int i = from, l = from, r = mid; i < to; ++i)
            buffer[i] = r == to || (l < mid && p[l] <= p[r]) ? p[l++] : p[r++];
        std::copy_n(buffer.begin() + from, to - from, p.begin() + from);
        return count;
    }
};
