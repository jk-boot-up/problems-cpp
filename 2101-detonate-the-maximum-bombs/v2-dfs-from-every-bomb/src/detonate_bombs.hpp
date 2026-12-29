#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class DetonateBombs {
public:
    int maximumDetonation(const std::vector<std::vector<int>>& bombs) {
        int best = 0;
        for (int i = 0; i < std::ssize(bombs); ++i) {
            std::vector<bool> gone(bombs.size());
            best = std::max(best, detonate(bombs, i, gone));
        }
        return best;
    }

private:
    int detonate(const std::vector<std::vector<int>>& bombs, int i, std::vector<bool>& gone) {
        gone[i] = true;
        int count = 1;
        for (int j = 0; j < std::ssize(bombs); ++j)
            if (!gone[j] && reaches(bombs[i], bombs[j])) count += detonate(bombs, j, gone);
        return count;
    }

    bool reaches(const std::vector<int>& a, const std::vector<int>& b) {
        long long dx = a[0] - b[0], dy = a[1] - b[1], r = a[2];
        return dx * dx + dy * dy <= r * r;
    }
};
