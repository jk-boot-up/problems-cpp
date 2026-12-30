#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class FourIntervals {
    struct Choice {
        long long weight = 0;
        std::vector<int> picks;  // sorted indices

        Choice add(int index, int w) const {
            Choice more{weight + w, picks};
            more.picks.insert(std::lower_bound(more.picks.begin(), more.picks.end(), index), index);
            return more;
        }

        bool beats(const Choice& o) const { return weight != o.weight ? weight > o.weight : picks < o.picks; }
    };

public:
    std::vector<int> maximumWeight(const std::vector<std::vector<int>>& intervals) {
        int n = std::ssize(intervals);
        std::vector<int> order(n);
        std::iota(order.begin(), order.end(), 0);
        std::sort(order.begin(), order.end(), [&](int a, int b) { return intervals[a][1] < intervals[b][1]; });
        std::vector<std::vector<Choice>> best(5, std::vector<Choice>(n + 1));
        for (int i = 0; i < n; ++i) {
            const std::vector<int>& interval = intervals[order[i]];
            int lo = 0, hi = i;  // number of intervals that end before this one starts
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (intervals[order[mid]][1] < interval[0]) lo = mid + 1;
                else hi = mid;
            }
            for (int c = 1; c <= 4; ++c) {
                Choice take = best[c - 1][lo].add(order[i], interval[2]);
                best[c][i + 1] = take.beats(best[c][i]) ? take : best[c][i];
            }
        }
        return best[4][n].picks;
    }
};
