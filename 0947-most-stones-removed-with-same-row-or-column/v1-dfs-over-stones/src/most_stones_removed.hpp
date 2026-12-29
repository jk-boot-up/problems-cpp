#pragma once

#include <iterator>
#include <vector>

class MostStonesRemoved {
public:
    int removeStones(const std::vector<std::vector<int>>& stones) {
        std::vector<bool> seen(stones.size());
        int groups = 0;
        for (int i = 0; i < std::ssize(stones); ++i) {
            if (seen[i]) continue;
            ++groups;
            visit(stones, i, seen);
        }
        return std::ssize(stones) - groups;
    }

private:
    void visit(const std::vector<std::vector<int>>& stones, int i, std::vector<bool>& seen) {
        seen[i] = true;
        for (int j = 0; j < std::ssize(stones); ++j)
            if (!seen[j] && (stones[i][0] == stones[j][0] || stones[i][1] == stones[j][1])) visit(stones, j, seen);
    }
};
