#pragma once

#include <cstdlib>
#include <vector>

class SlidingPuzzle {
    inline static const std::vector<std::vector<int>> NEXT = {{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4}};

public:
    int slidingPuzzle(const std::vector<std::vector<int>>& board) {
        std::vector<int> a(6);
        for (int i = 0; i < 6; ++i) a[i] = board[i / 3][i % 3];
        int inversions = 0, zero = 0;
        for (int i = 0; i < 6; ++i) {
            if (a[i] == 0) zero = i;
            for (int j = 0; j < i; ++j)
                if (a[i] > 0 && a[j] > a[i]) ++inversions;
        }
        if (inversions % 2 == 1) return -1;
        for (int limit = 0;; ++limit)
            if (search(a, zero, -1, limit)) return limit;
    }

private:
    bool search(std::vector<int>& a, int zero, int from, int left) {
        int bound = 0;
        for (int i = 0; i < 6; ++i)
            if (a[i] > 0) bound += std::abs(i / 3 - (a[i] - 1) / 3) + std::abs(i % 3 - (a[i] - 1) % 3);
        if (bound == 0) return true;
        if (bound > left) return false;
        for (int to : NEXT[zero]) {
            if (to == from) continue;
            a[zero] = a[to];
            a[to] = 0;
            bool solved = search(a, to, zero, left - 1);
            a[to] = a[zero];
            a[zero] = 0;
            if (solved) return true;
        }
        return false;
    }
};
