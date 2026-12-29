#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class Skyline {
public:
    std::vector<std::vector<int>> getSkyline(const std::vector<std::vector<int>>& buildings) {
        std::vector<int> xs(2 * buildings.size());
        for (int i = 0; i < std::ssize(buildings); ++i) {
            xs[2 * i] = buildings[i][0];
            xs[2 * i + 1] = buildings[i][1];
        }
        std::sort(xs.begin(), xs.end());
        std::vector<std::vector<int>> out;
        for (int k = 0; k < std::ssize(xs); ++k) {
            int x = xs[k];
            if (k > 0 && x == xs[k - 1]) continue;
            int h = 0;
            for (const std::vector<int>& b : buildings)
                if (b[0] <= x && x < b[1]) h = std::max(h, b[2]);
            if (out.empty() || out.back()[1] != h) out.push_back({x, h});
        }
        return out;
    }
};
