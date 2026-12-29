#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximizeDistance {
public:
    int maxDistToClosest(const std::vector<int>& seats) {
        int n = std::ssize(seats), best = 0;
        std::vector<int> left(n);
        std::vector<int> right(n);
        for (int i = 0; i < n; ++i) left[i] = seats[i] == 1 ? 0 : i == 0 ? n : left[i - 1] + 1;
        for (int i = n - 1; i >= 0; --i) right[i] = seats[i] == 1 ? 0 : i == n - 1 ? n : right[i + 1] + 1;
        for (int i = 0; i < n; ++i) best = std::max(best, std::min(left[i], right[i]));
        return best;
    }
};
