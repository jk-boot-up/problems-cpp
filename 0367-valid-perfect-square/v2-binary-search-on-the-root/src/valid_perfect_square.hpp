#pragma once

#include <algorithm>
#include <numeric>

class ValidPerfectSquare {
public:
    bool isPerfectSquare(int num) {
        long long lo = 1, hi = std::min(num, 46340);
        while (lo <= hi) {
            long long mid = std::midpoint(lo, hi), sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
};
