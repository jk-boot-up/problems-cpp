#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class TaxiEarnings {
public:
    long long maxTaxiEarnings(int /* n */, const std::vector<std::vector<int>>& rides) {
        std::vector<std::vector<int>> r = rides;
        std::sort(r.begin(), r.end(), [](const auto& a, const auto& b) { return a[1] < b[1]; });
        std::vector<long long> best(r.size() + 1);
        for (int i = 0; i < std::ssize(r); ++i) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (r[mid][1] <= r[i][0]) lo = mid + 1;
                else hi = mid;
            }
            best[i + 1] = std::max(best[i], best[lo] + r[i][1] - r[i][0] + r[i][2]);
        }
        return best.back();
    }
};
