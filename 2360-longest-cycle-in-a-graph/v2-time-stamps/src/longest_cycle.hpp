#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestCycle {
public:
    int longestCycle(const std::vector<int>& edges) {
        std::vector<int> time(edges.size());
        int clock = 1, best = -1;
        for (int i = 0; i < std::ssize(edges); ++i) {
            int start = clock, at = i;
            while (at != -1 && time[at] == 0) {
                time[at] = clock++;
                at = edges[at];
            }
            if (at != -1 && time[at] >= start) best = std::max(best, clock - time[at]);
        }
        return best;
    }
};
