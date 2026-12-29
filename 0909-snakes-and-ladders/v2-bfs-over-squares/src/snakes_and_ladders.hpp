#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class SnakesAndLadders {
public:
    int snakesAndLadders(const std::vector<std::vector<int>>& board) {
        int n = std::ssize(board), target = n * n;
        std::vector<int> dist(target + 1, -1);
        dist[1] = 0;
        std::queue<int> queue;
        queue.push(1);
        while (!queue.empty()) {
            int s = queue.front();
            queue.pop();
            if (s == target) return dist[s];
            for (int next = s + 1; next <= std::min(s + 6, target); ++next) {
                int r = n - 1 - (next - 1) / n, c = (next - 1) % n;
                if ((n - 1 - r) % 2 == 1) c = n - 1 - c;
                int dest = board[r][c] == -1 ? next : board[r][c];
                if (dist[dest] == -1) {
                    dist[dest] = dist[s] + 1;
                    queue.push(dest);
                }
            }
        }
        return -1;
    }
};
