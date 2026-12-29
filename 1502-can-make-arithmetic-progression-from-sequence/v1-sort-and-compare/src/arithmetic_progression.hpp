#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ArithmeticProgression {
public:
    bool canMakeArithmeticProgression(const std::vector<int>& arr) {
        std::vector<int> a = arr;
        std::sort(a.begin(), a.end());
        for (int i = 2; i < std::ssize(a); ++i)
            if (a[i] - a[i - 1] != a[1] - a[0]) return false;
        return true;
    }
};
