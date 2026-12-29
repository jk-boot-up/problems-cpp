#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CyclicShifts {
public:
    bool areSimilar(const std::vector<std::vector<int>>& mat, int k) {
        for (int r = 0; r < std::ssize(mat); ++r) {
            std::vector<int> row = mat[r];
            for (int step = 0; step < k; ++step) {
                if (r % 2 == 0) std::rotate(row.begin(), row.begin() + 1, row.end());  // one step to the left
                else std::rotate(row.begin(), row.end() - 1, row.end());               // one step to the right
            }
            if (row != mat[r]) return false;
        }
        return true;
    }
};
