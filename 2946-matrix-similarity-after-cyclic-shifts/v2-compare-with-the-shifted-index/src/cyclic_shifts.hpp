#pragma once

#include <iterator>
#include <vector>

class CyclicShifts {
public:
    bool areSimilar(const std::vector<std::vector<int>>& mat, int k) {
        for (const std::vector<int>& row : mat)
            for (int c = 0; c < std::ssize(row); ++c)
                if (row[c] != row[(c + k) % std::ssize(row)]) return false;
        return true;
    }
};
