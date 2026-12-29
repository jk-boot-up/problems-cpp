#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximizeDistance {
public:
    int maxDistToClosest(const std::vector<int>& seats) {
        int last = -1, best = 0;
        for (int i = 0; i < std::ssize(seats); ++i) {
            if (seats[i] == 0) continue;
            best = last < 0 ? i : std::max(best, (i - last) / 2);
            last = i;
        }
        return std::max(best, static_cast<int>(seats.size()) - 1 - last);
    }
};
