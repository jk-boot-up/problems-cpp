#pragma once

#include <algorithm>
#include <vector>

#include "my_hash_set.hpp"

class WalkingRobot {
public:
    int robotSim(const std::vector<int>& commands, const std::vector<std::vector<int>>& obstacles) {
        MyHashSet<long long> blocked;
        for (const std::vector<int>& o : obstacles) blocked.insert(key(o[0], o[1]));
        std::vector<int> dx = {0, 1, 0, -1};
        std::vector<int> dy = {1, 0, -1, 0};
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c == -1) d = (d + 1) % 4;
            else if (c == -2) d = (d + 3) % 4;
            for (; c > 0 && !blocked.contains(key(x + dx[d], y + dy[d])); --c) {
                x += dx[d];
                y += dy[d];
            }
            best = std::max(best, x * x + y * y);
        }
        return best;
    }

private:
    long long key(int x, int y) { return x * 1'000'003LL + y; }
};
