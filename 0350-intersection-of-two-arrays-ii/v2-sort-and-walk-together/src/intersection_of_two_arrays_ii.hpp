#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class IntersectionOfTwoArraysII {
public:
    std::vector<int> intersect(std::vector<int> a, std::vector<int> b) {
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        std::vector<int> out;
        for (int i = 0, j = 0; i < std::ssize(a) && j < std::ssize(b);) {
            if (a[i] < b[j]) {
                ++i;
            } else if (a[i] > b[j]) {
                ++j;
            } else {
                out.push_back(a[i]);
                ++i;
                ++j;
            }
        }
        return out;
    }
};
