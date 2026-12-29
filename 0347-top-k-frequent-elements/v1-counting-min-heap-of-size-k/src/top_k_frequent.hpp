#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "my_hash_map.hpp"

class TopKFrequent {
public:
    std::vector<int> topKFrequent(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        for (const auto& e : count) {
            heap.push({e.key, e.value});
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<int> out(k);
        for (int i = 0; i < k; ++i) {
            out[i] = heap.top()[0];
            heap.pop();
        }
        return out;
    }
};
