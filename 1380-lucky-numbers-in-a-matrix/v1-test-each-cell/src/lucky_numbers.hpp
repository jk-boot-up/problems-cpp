#pragma once

#include <iterator>
#include <vector>

class LuckyNumbers {
public:
    std::vector<int> luckyNumbers(const std::vector<std::vector<int>>& matrix) {
        std::vector<int> lucky;
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c)
                if (isLucky(matrix, r, c)) lucky.push_back(matrix[r][c]);
        return lucky;
    }

private:
    bool isLucky(const std::vector<std::vector<int>>& matrix, int r, int c) {
        for (int x : matrix[r])
            if (x < matrix[r][c]) return false;
        for (const std::vector<int>& row : matrix)
            if (row[c] > matrix[r][c]) return false;
        return true;
    }
};
