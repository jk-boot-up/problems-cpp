#pragma once

#include <algorithm>

class ValidPerfectSquare {
public:
    bool isPerfectSquare(int num) {
        long long lo = 1, hi = std::min(num, 46340);
        while (lo <= hi) {
            long long mid = lo + (hi - lo) / 2, sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
};
