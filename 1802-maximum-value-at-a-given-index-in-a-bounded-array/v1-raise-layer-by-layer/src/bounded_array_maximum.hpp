#pragma once

#include <algorithm>

class BoundedArrayMaximum {
public:
    int maxValue(int n, int index, int maxSum) {
        int value = 1, left = index, right = index, rest = maxSum - n;
        while (right - left + 1 < n && rest >= right - left + 1) {
            rest -= right - left + 1;
            ++value;
            left = std::max(0, left - 1);
            right = std::min(n - 1, right + 1);
        }
        return right - left + 1 == n ? value + rest / n : value;
    }
};
