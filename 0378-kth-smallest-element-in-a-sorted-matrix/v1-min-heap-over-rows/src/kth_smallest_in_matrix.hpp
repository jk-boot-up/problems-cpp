#pragma once

#include <iterator>
#include <queue>
#include <vector>

class KthSmallestInMatrix {
public:
    int kthSmallest(const std::vector<std::vector<int>>& matrix, int k) {
        int n = std::ssize(matrix);
        auto larger = [&](const std::vector<int>& a, const std::vector<int>& b) {
            return matrix[a[0]][a[1]] > matrix[b[0]][b[1]];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(larger)> heap(larger);
        for (int r = 0; r < n; ++r) heap.push({r, 0});
        for (int i = 1; i < k; ++i) {
            std::vector<int> cur = heap.top();
            heap.pop();
            if (cur[1] + 1 < n) heap.push({cur[0], cur[1] + 1});
        }
        return matrix[heap.top()[0]][heap.top()[1]];
    }
};
