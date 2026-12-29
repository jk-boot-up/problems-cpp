#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class Skyline {
public:
    std::vector<std::vector<int>> getSkyline(const std::vector<std::vector<int>>& buildings) {
        int m = std::ssize(buildings);
        std::vector<int> xs(2 * m);
        for (int i = 0; i < m; ++i) {
            xs[2 * i] = buildings[i][0];
            xs[2 * i + 1] = buildings[i][1];
        }
        std::sort(xs.begin(), xs.end());
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        std::vector<std::vector<int>> out;
        int next = 0;
        for (int k = 0; k < std::ssize(xs); ++k) {
            int x = xs[k];
            if (k > 0 && x == xs[k - 1]) continue;
            while (next < m && buildings[next][0] <= x) {
                heap.push({buildings[next][2], buildings[next][1]});
                ++next;
            }
            while (!heap.empty() && heap.top()[1] <= x) heap.pop();
            int h = heap.empty() ? 0 : heap.top()[0];
            if (out.empty() || out.back()[1] != h) out.push_back({x, h});
        }
        return out;
    }
};
