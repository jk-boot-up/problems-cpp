#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <numeric>
#include <vector>

class AllocateMailboxes {
public:
    int minDistance(const std::vector<int>& houses, int k) {
        std::vector<int> h = houses;
        std::sort(h.begin(), h.end());
        return serve(h, 0, k);
    }

private:
    int serve(const std::vector<int>& h, int from, int k) {
        if (from == std::ssize(h)) return 0;
        if (k == 0) return INT_MAX;
        int best = INT_MAX;
        for (int to = from; to < std::ssize(h); ++to) {
            int rest = serve(h, to + 1, k - 1);
            if (rest == INT_MAX) continue;
            int median = h[std::midpoint(from, to)];
            for (int i = from; i <= to; ++i) rest += std::abs(h[i] - median);
            best = std::min(best, rest);
        }
        return best;
    }
};
