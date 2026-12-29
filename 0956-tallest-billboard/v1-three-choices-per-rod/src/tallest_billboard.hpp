#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class TallestBillboard {
    int best = 0;

public:
    int tallestBillboard(const std::vector<int>& rods) {
        int total = 0;
        for (int r : rods) total += r;
        best = 0;
        place(rods, 0, 0, 0, total);
        return best;
    }

private:
    void place(const std::vector<int>& rods, int i, int left, int right, int rest) {
        if (left == right) best = std::max(best, left);
        if (i == std::ssize(rods) || left + right + rest <= 2 * best) return;
        rest -= rods[i];
        place(rods, i + 1, left + rods[i], right, rest);
        place(rods, i + 1, left, right + rods[i], rest);
        place(rods, i + 1, left, right, rest);
    }
};
