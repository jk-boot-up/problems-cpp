#pragma once

#include <iterator>
#include <vector>

class ConstructQuadTree {
public:
    /** Quad tree node. */
    struct Node {
        bool val;
        bool isLeaf;
        Node* topLeft = nullptr;
        Node* topRight = nullptr;
        Node* bottomLeft = nullptr;
        Node* bottomRight = nullptr;
    };

    Node* construct(const std::vector<std::vector<int>>& grid) { return build(grid, 0, 0, std::ssize(grid)); }

private:
    Node* build(const std::vector<std::vector<int>>& grid, int r, int c, int size) {
        if (uniform(grid, r, c, size)) return new Node{grid[r][c] == 1, true};
        int h = size / 2;
        return new Node{true,
                        false,
                        build(grid, r, c, h),
                        build(grid, r, c + h, h),
                        build(grid, r + h, c, h),
                        build(grid, r + h, c + h, h)};
    }

    bool uniform(const std::vector<std::vector<int>>& grid, int r, int c, int size) {
        for (int i = r; i < r + size; ++i)
            for (int j = c; j < c + size; ++j)
                if (grid[i][j] != grid[r][c]) return false;
        return true;
    }
};
