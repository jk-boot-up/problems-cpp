#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestCycle {
public:
    int longestCycle(const std::vector<int>& edges) {
        int n = std::ssize(edges), best = -1;
        std::vector<int> in(n);
        for (int to : edges)
            if (to >= 0) ++in[to];
        for (int i = 0; i < n; ++i) {
            for (int at = i; at >= 0 && in[at] == 0; at = edges[at]) {
                in[at] = -1;  // removed
                if (edges[at] < 0) break;
                --in[edges[at]];
            }
        }
        for (int i = 0; i < n; ++i) {
            int length = 0;
            for (int at = i; in[at] > 0; at = edges[at]) {
                in[at] = -1;
                ++length;
            }
            if (length > 0) best = std::max(best, length);
        }
        return best;
    }
};
