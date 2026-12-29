#pragma once

#include <string>

#include "my_hash_map.hpp"

class AllOne {
    MyHashMap<std::string, int> count;

public:
    AllOne() {}

    void inc(const std::string& key) { ++count[key]; }

    void dec(const std::string& key) {
        if ((--count[key]) == 0) count.erase(key);
    }

    std::string getMaxKey() {
        std::string best = "";
        for (const std::string& k : count.keys())
            if (best.empty() || count.at(k) > count.at(best)) best = k;
        return best;
    }

    std::string getMinKey() {
        std::string best = "";
        for (const std::string& k : count.keys())
            if (best.empty() || count.at(k) < count.at(best)) best = k;
        return best;
    }
};
