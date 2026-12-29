#pragma once

#include <algorithm>
#include <map>
#include <optional>

#include "my_hash_map.hpp"

class StockPrice {
    MyHashMap<int, int> priceAt;
    std::map<int, int> prices;  // price -> number of timestamps with it
    int latest = 0;

public:
    void update(int timestamp, int price) {
        if (std::optional<int> old = priceAt.get(timestamp)) {
            auto entry = prices.find(*old);
            if (--entry->second == 0) prices.erase(entry);
        }
        priceAt[timestamp] = price;
        ++prices[price];
        latest = std::max(latest, timestamp);
    }

    int current() { return priceAt.at(latest); }

    int maximum() { return prices.rbegin()->first; }

    int minimum() { return prices.begin()->first; }
};
