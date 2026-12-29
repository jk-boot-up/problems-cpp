#pragma once

#include <climits>
#include <iterator>
#include <string>

class NextGreaterElementIII {
public:
    int nextGreaterElement(int n) {
        std::string d = std::to_string(n);
        int i = std::ssize(d) - 2;
        while (i >= 0 && d[i] >= d[i + 1]) --i;
        if (i < 0) return -1;
        int j = std::ssize(d) - 1;
        while (d[j] <= d[i]) --j;
        char t = d[i];
        d[i] = d[j];
        d[j] = t;
        for (int l = i + 1, r = std::ssize(d) - 1; l < r; ++l, --r) {
            t = d[l];
            d[l] = d[r];
            d[r] = t;
        }
        long long value = std::stoll(d);
        return value > INT_MAX ? -1 : static_cast<int>(value);
    }
};
