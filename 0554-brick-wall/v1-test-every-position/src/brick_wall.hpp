#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BrickWall {
public:
    int leastBricks(const std::vector<std::vector<int>>& wall) {
        int best = std::ssize(wall);
        for (const std::vector<int>& row : wall) {
            int at = 0;
            for (int i = 0; i < std::ssize(row) - 1; ++i) {
                at += row[i];
                best = std::min(best, crossed(wall, at));
            }
        }
        return best;
    }

private:
    int crossed(const std::vector<std::vector<int>>& wall, int position) {
        int count = 0;
        for (const std::vector<int>& row : wall) {
            int at = 0;
            for (int width : row)
                if ((at += width) >= position) break;
            if (at != position) ++count;
        }
        return count;
    }
};
