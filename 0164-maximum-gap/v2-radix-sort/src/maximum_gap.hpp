#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class MaximumGap {
public:
    int maximumGap(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        for (int shift = 0; shift < 32; shift += 16) {
            std::vector<int> start((1 << 16) + 1);
            std::vector<int> out(a.size());
            for (int x : a) ++start[((x >> shift) & 0xFFFF) + 1];
            for (int i = 1; i < std::ssize(start); ++i) start[i] += start[i - 1];
            for (int x : a) out[start[(x >> shift) & 0xFFFF]++] = x;
            a = std::move(out);
        }
        int gap = 0;
        for (int i = 1; i < std::ssize(a); ++i) gap = std::max(gap, a[i] - a[i - 1]);
        return gap;
    }
};
