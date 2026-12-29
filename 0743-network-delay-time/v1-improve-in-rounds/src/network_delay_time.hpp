#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class NetworkDelayTime {
public:
    int networkDelayTime(const std::vector<std::vector<int>>& times, int n, int k) {
        int unknown = INT_MAX / 2;
        std::vector<int> arrival(n + 1, unknown);
        arrival[0] = arrival[k] = 0;
        bool changed = true;
        while (changed) {
            changed = false;
            for (const std::vector<int>& t : times) {
                if (arrival[t[0]] + t[2] >= arrival[t[1]]) continue;
                arrival[t[1]] = arrival[t[0]] + t[2];
                changed = true;
            }
        }
        int last = *std::max_element(arrival.begin(), arrival.end());
        return last >= unknown ? -1 : last;
    }
};
