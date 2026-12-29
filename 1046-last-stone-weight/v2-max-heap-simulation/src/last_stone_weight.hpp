#pragma once

#include <iterator>
#include <queue>
#include <vector>

class LastStoneWeight {
public:
    int lastStoneWeight(const std::vector<int>& stones) {
        std::priority_queue<int> heap;
        for (int s : stones) heap.push(s);
        while (std::ssize(heap) > 1) {
            int y = heap.top();
            heap.pop();
            int x = heap.top();
            heap.pop();
            if (y > x) heap.push(y - x);
        }
        return heap.empty() ? 0 : heap.top();
    }
};
