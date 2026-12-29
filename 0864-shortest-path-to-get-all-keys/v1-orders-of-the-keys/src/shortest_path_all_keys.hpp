#pragma once

#include <algorithm>
#include <cctype>
#include <climits>
#include <iterator>
#include <queue>
#include <string>
#include <vector>

class ShortestPathAllKeys {
    std::vector<std::string> grid;
    int all = 0;
    int best = 0;

public:
    int shortestPathAllKeys(const std::vector<std::string>& grid) {
        this->grid = grid;
        all = 0;
        best = INT_MAX;
        int start = 0, n = std::ssize(grid[0]);
        for (int i = 0; i < std::ssize(grid) * n; ++i) {
            char x = grid[i / n][i % n];
            if (x == '@') start = i;
            if (std::islower(x)) all |= 1 << (x - 'a');
        }
        collect(start, 0, 0);
        return best == INT_MAX ? -1 : best;
    }

private:
    void collect(int from, int keys, int steps) {
        if (keys == all) best = std::min(best, steps);
        if (keys == all || steps >= best) return;
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<int> distance(m * n, -1);
        distance[from] = 0;
        std::queue<int> queue;
        queue.push(from);
        while (!queue.empty()) {
            int at = queue.front();
            queue.pop();
            char here = grid[at / n][at % n];
            if (std::islower(here) && ((keys >> (here - 'a')) & 1) == 0) {
                collect(at, keys | (1 << (here - 'a')), steps + distance[at]);
                continue;  // passing a new key means collecting it
            }
            for (int d = 0; d < 4; ++d) {
                int r = at / n + (d - 1) % 2, c = at % n + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || distance[r * n + c] >= 0) continue;
                char x = grid[r][c];
                if (x == '#' || (std::isupper(x) && ((keys >> (x - 'A')) & 1) == 0)) continue;
                distance[r * n + c] = distance[at] + 1;
                queue.push(r * n + c);
            }
        }
    }
};
