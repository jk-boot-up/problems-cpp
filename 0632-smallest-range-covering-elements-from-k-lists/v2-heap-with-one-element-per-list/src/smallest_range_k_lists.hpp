#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <queue>
#include <vector>

class SmallestRangeKLists {
public:
    std::vector<int> smallestRange(const std::vector<std::vector<int>>& nums) {
        // value, list, index
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        int max = INT_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int x = nums[i].front();
            heap.push({x, i, 0});
            max = std::max(max, x);
        }
        std::vector<int> best = {heap.top()[0], max};
        while (true) {
            std::vector<int> min = heap.top();
            heap.pop();
            if (max - min[0] < best[1] - best[0]) best = {min[0], max};
            const std::vector<int>& list = nums[min[1]];
            if (min[2] + 1 == std::ssize(list)) return best;
            int x = list[min[2] + 1];
            max = std::max(max, x);
            heap.push({x, min[1], min[2] + 1});
        }
    }
};
