#pragma once

#include <algorithm>
#include <functional>
#include <queue>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"

class StockPrice {
    using Record = std::pair<int, int>;  // price, timestamp

    MyHashMap<int, int> priceAt;
    std::priority_queue<Record> highest;
    std::priority_queue<Record, std::vector<Record>, std::greater<>> lowest;
    int latest = 0;

public:
    void update(int timestamp, int price) {
        priceAt[timestamp] = price;
        highest.emplace(price, timestamp);
        lowest.emplace(price, timestamp);
        latest = std::max(latest, timestamp);
    }

    int current() { return priceAt.at(latest); }

    int maximum() { return top(highest); }

    int minimum() { return top(lowest); }

private:
    /** The best price that is still valid; records that were corrected later are thrown away. */
    template <typename Heap>
    int top(Heap& heap) {
        while (priceAt.at(heap.top().second) != heap.top().first) heap.pop();
        return heap.top().first;
    }
};
