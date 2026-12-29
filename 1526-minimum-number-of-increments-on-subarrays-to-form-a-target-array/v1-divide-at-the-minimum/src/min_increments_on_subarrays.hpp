#pragma once

#include <vector>

class MinIncrementsOnSubarrays {
public:
    int minNumberOperations(const std::vector<int>& target) {
        return solve(target, 0, static_cast<int>(target.size()), 0);
    }

private:
    int solve(const std::vector<int>& a, int from, int to, int base) {
        if (from >= to) return 0;
        int low = from;
        for (int i = from; i < to; ++i)
            if (a[i] < a[low]) low = i;
        return a[low] - base + solve(a, from, low, a[low]) + solve(a, low + 1, to, a[low]);
    }
};
