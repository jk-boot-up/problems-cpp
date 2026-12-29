#pragma once

#include <algorithm>
#include <iterator>
#include <set>
#include <vector>

#include "my_hash_map.hpp"

class WalkingRobot {
public:
    int robotSim(const std::vector<int>& commands, const std::vector<std::vector<int>>& obstacles) {
        MyHashMap<int, std::set<int>> columns, rows;
        for (const std::vector<int>& o : obstacles) {
            columns[o[0]].insert(o[1]);
            rows[o[1]].insert(o[0]);
        }
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c < 0) {
                d = (d + (c == -1 ? 1 : 3)) % 4;
                continue;
            }
            if (d % 2 == 0) y = walk(columns.find(x), y, d == 0 ? c : -c);
            else x = walk(rows.find(y), x, d == 1 ? c : -c);
            best = std::max(best, x * x + y * y);
        }
        return best;
    }

private:
    int walk(const std::set<int>* line, int from, int by) {
        if (line == nullptr) return from + by;
        if (by > 0) {
            auto block = line->upper_bound(from);
            return block == line->end() ? from + by : std::min(from + by, *block - 1);
        }
        auto block = line->lower_bound(from);
        return block == line->begin() ? from + by : std::max(from + by, *std::prev(block) + 1);
    }
};
