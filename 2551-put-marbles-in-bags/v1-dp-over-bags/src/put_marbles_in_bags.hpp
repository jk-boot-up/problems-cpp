#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <utility>
#include <vector>

class PutMarblesInBags {
public:
    long long putMarbles(const std::vector<int>& weights, int k) { return best(weights, k, 1) + best(weights, k, -1); }

private:
    /** The largest score, with every weight multiplied by sign. */
    long long best(const std::vector<int>& w, int k, int sign) {
        int n = std::ssize(w);
        long long none = LLONG_MIN / 2;
        std::vector<long long> prev(n + 1, none);
        prev[0] = 0;
        for (int b = 1; b <= k; ++b) {
            std::vector<long long> next(n + 1, none);
            for (int j = b; j <= n; ++j)
                for (int i = b - 1; i < j; ++i)
                    next[j] = std::max(next[j], prev[i] + static_cast<long long>(sign) * (w[i] + w[j - 1]));
            prev = std::move(next);
        }
        return prev[n];
    }
};
