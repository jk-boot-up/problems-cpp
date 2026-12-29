#pragma once

#include <iterator>
#include <queue>
#include <vector>

class KClosestPoints {
public:
    std::vector<std::vector<int>> kClosest(const std::vector<std::vector<int>>& points, int k) {
        auto closer = [](const std::vector<int>& a, const std::vector<int>& b) { return dist(a) < dist(b); };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(closer)> heap(closer);
        for (const std::vector<int>& p : points) {
            heap.push(p);  // the farthest point is on top
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<std::vector<int>> out;
        for (; !heap.empty(); heap.pop()) out.push_back(heap.top());
        return out;
    }

private:
    static int dist(const std::vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; }
};
