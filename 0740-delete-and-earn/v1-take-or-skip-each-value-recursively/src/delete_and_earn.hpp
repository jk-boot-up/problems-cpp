#pragma once

#include <algorithm>
#include <iterator>
#include <map>
#include <utility>
#include <vector>

class DeleteAndEarn {
public:
    int deleteAndEarn(const std::vector<int>& nums) {
        std::map<int, int> sums;
        for (int x : nums) sums[x] += x;
        std::vector<std::pair<int, int>> points(sums.begin(), sums.end());  // value, points; sorted by value
        return best(points, 0);
    }

private:
    int best(const std::vector<std::pair<int, int>>& points, int i) {
        if (i >= std::ssize(points)) return 0;
        bool neighbour = i + 1 < std::ssize(points) && points[i + 1].first == points[i].first + 1;
        int take = points[i].second + best(points, neighbour ? i + 2 : i + 1);
        return std::max(take, best(points, i + 1));
    }
};
