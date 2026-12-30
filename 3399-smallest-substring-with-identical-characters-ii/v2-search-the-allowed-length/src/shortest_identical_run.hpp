#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <string>

class ShortestIdenticalRun {
public:
    int minLength(const std::string& s, int numOps) {
        int n = std::ssize(s), odd = 0;
        for (int i = 0; i < n; ++i)
            if ((s[i] - '0') != i % 2) ++odd;
        if (std::min(odd, n - odd) <= numOps) return 1;
        int lo = 2, hi = n;
        while (lo < hi) {
            int length = std::midpoint(lo, hi);
            if (flips(s, length) <= numOps) hi = length;
            else lo = length + 1;
        }
        return lo;
    }

private:
    int flips(const std::string& s, int length) {
        int flips = 0;
        for (int i = 0, from = 0; i <= std::ssize(s); ++i) {
            if (i < std::ssize(s) && s[i] == s[from]) continue;
            flips += (i - from) / (length + 1);
            from = i;
        }
        return flips;
    }
};
