#pragma once

#include <iterator>
#include <vector>

class MinSidewayJumps {
public:
    int minSideJumps(const std::vector<int>& obstacles) {
        int lane = 2, jumps = 0;
        for (int i = 0; i + 1 < std::ssize(obstacles); ++i) {
            if (obstacles[i + 1] != lane) continue;
            ++jumps;
            int k = i + 1, here = obstacles[i];
            if (here != 0) lane = 6 - lane - here;  // only one lane is free at this point
            else {
                while (k < std::ssize(obstacles) && (obstacles[k] == lane || obstacles[k] == 0)) ++k;
                lane = k == std::ssize(obstacles) ? lane % 3 + 1 : 6 - lane - obstacles[k];
            }
        }
        return jumps;
    }
};
