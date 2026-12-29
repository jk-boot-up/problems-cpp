#pragma once

#include <algorithm>
#include <vector>

class TimeToInform {
public:
    int numOfMinutes(int n, int /* headID */, std::vector<int>& manager, std::vector<int>& informTime) {
        int latest = 0;
        for (int i = 0; i < n; ++i) {
            int time = 0;
            for (int p = i; manager[p] >= 0; p = manager[p]) time += informTime[manager[p]];
            latest = std::max(latest, time);
            for (int p = i; manager[p] >= 0;) {
                int above = manager[p], timeAbove = time - informTime[above];
                informTime[p] += time;
                manager[p] = -1;
                time = timeAbove;
                p = above;
            }
        }
        return latest;
    }
};
