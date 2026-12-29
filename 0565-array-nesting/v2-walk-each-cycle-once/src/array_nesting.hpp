#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ArrayNesting {
public:
    int arrayNesting(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int best = 0;
        for (int i = 0; i < std::ssize(a); ++i) {
            int len = 0;
            for (int j = i; a[j] != -1; ++len) {
                int next = a[j];
                a[j] = -1;
                j = next;
            }
            best = std::max(best, len);
        }
        return best;
    }
};
