#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class UniquePathsThree {
    MyHashMap<int, int> memo;
    std::vector<std::vector<int>> grid;
    int all = 0;

public:
    int uniquePathsIII(const std::vector<std::vector<int>>& grid) {
        this->grid = grid;
        memo = {};
        all = 0;
        int start = 0;
        for (int i = 0; i < std::ssize(grid) * std::ssize(grid[0]); ++i) {
            int x = grid[i / std::ssize(grid[0])][i % std::ssize(grid[0])];
            if (x >= 0) all |= 1 << i;
            if (x == 1) start = i;
        }
        return ways(start, 1 << start);
    }

private:
    int ways(int cell, int seen) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), r = cell / n, c = cell % n;
        if (grid[r][c] == 2) return seen == all ? 1 : 0;
        int key = (seen << 5) | cell;
        if (memo.contains(key)) return memo.at(key);
        int sum = 0;
        std::vector<std::vector<int>> next = {{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}};
        for (const std::vector<int>& p : next) {
            if (p[0] < 0 || p[1] < 0 || p[0] == m || p[1] == n) continue;
            int to = p[0] * n + p[1];
            if (((all >> to) & 1) == 1 && ((seen >> to) & 1) == 0) sum += ways(to, seen | (1 << to));
        }
        memo[key] = sum;
        return sum;
    }
};
