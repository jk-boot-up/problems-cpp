#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class DistancedSequence {
    std::vector<int> best;

public:
    std::vector<int> constructDistancedSequence(int n) {
        best.assign(2 * n - 1, 0);
        std::vector<int> sequence(2 * n - 1);
        place(sequence, n);
        return best;
    }

private:
    void place(std::vector<int>& sequence, int x) {
        if (x == 0) {
            best = std::max(best, sequence);  // vectors compare element by element
            return;
        }
        int distance = x == 1 ? 0 : x;
        for (int i = 0; i + distance < std::ssize(sequence); ++i) {
            if (sequence[i] != 0 || sequence[i + distance] != 0) continue;
            sequence[i] = sequence[i + distance] = x;
            place(sequence, x - 1);
            sequence[i] = sequence[i + distance] = 0;
        }
    }
};
