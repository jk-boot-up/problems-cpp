#pragma once

#include <iterator>
#include <vector>

class DistancedSequence {
public:
    std::vector<int> constructDistancedSequence(int n) {
        std::vector<int> sequence(2 * n - 1);
        std::vector<bool> used(n + 1);
        fill(sequence, used, 0);
        return sequence;
    }

private:
    bool fill(std::vector<int>& sequence, std::vector<bool>& used, int place) {
        while (place < std::ssize(sequence) && sequence[place] != 0) ++place;
        if (place == std::ssize(sequence)) return true;
        for (int x = std::ssize(used) - 1; x > 0; --x) {
            int partner = x == 1 ? place : place + x;
            if (used[x] || partner >= std::ssize(sequence) || sequence[partner] != 0) continue;
            used[x] = true;
            sequence[place] = sequence[partner] = x;
            if (fill(sequence, used, place + 1)) return true;
            sequence[place] = sequence[partner] = 0;
            used[x] = false;
        }
        return false;
    }
};
