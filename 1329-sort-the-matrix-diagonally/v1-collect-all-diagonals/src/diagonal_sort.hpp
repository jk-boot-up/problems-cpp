#pragma once

#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class DiagonalSort {
    using MinHeap = std::priority_queue<int, std::vector<int>, std::greater<>>;

public:
    std::vector<std::vector<int>> diagonalSort(std::vector<std::vector<int>> mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        std::vector<MinHeap> heaps(m + n);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) heaps[r - c + n].push(mat[r][c]);
        }
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                mat[r][c] = heaps[r - c + n].top();
                heaps[r - c + n].pop();
            }
        }
        return mat;
    }
};
