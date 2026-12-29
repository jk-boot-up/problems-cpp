#pragma once

#include <cctype>
#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

class ShortestPathAllKeys {
public:
    int shortestPathAllKeys(const std::vector<std::string>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), all = 0;
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                char x = grid[r][c];
                if (x == '@') queue.push({r, c, 0});
                if (std::islower(x)) all |= 1 << (x - 'a');
            }
        }
        std::vector<std::vector<std::vector<bool>>> seen(m,
                                                         std::vector<std::vector<bool>>(n, std::vector<bool>(all + 1)));
        std::vector<std::vector<int>> directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (int steps = 1; !queue.empty(); ++steps) {
            for (int left = std::ssize(queue); left > 0; --left) {
                std::vector<int> s = std::move(queue.front());
                queue.pop();
                for (const std::vector<int>& d : directions) {
                    int r = s[0] + d[0], c = s[1] + d[1], keys = s[2];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r][c] == '#') continue;
                    char x = grid[r][c];
                    if (std::isupper(x) && ((keys >> (x - 'A')) & 1) == 0) continue;
                    if (std::islower(x)) keys |= 1 << (x - 'a');
                    if (keys == all) return steps;
                    if (seen[r][c][keys]) continue;
                    seen[r][c][keys] = true;
                    queue.push({r, c, keys});
                }
            }
        }
        return -1;
    }
};
