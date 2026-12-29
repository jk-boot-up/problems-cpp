#pragma once

#include <iterator>
#include <stack>
#include <utility>
#include <vector>

class FloodFill {
public:
    std::vector<std::vector<int>> floodFill(std::vector<std::vector<int>> image, int sr, int sc, int color) {
        int old = image[sr][sc];
        if (old == color) return image;
        int m = std::ssize(image), n = std::ssize(image[0]);
        std::stack<std::vector<int>> stack;
        stack.push({sr, sc});
        image[sr][sc] = color;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> p = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r >= 0 && r < m && c >= 0 && c < n && image[r][c] == old) {
                    image[r][c] = color;
                    stack.push({r, c});
                }
            }
        }
        return image;
    }
};
