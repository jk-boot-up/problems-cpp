#pragma once

#include <iterator>
#include <vector>

class MissingAndRepeated {
public:
    std::vector<int> findMissingAndRepeatedValues(const std::vector<std::vector<int>>& grid) {
        std::vector<int> count(grid.size() * grid.size() + 1);
        std::vector<int> out(2);
        for (const std::vector<int>& row : grid)
            for (int x : row) ++count[x];
        for (int x = 1; x < std::ssize(count); ++x) {
            if (count[x] == 2) out[0] = x;
            if (count[x] == 0) out[1] = x;
        }
        return out;
    }
};
