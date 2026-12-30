#pragma once

#include <iterator>
#include <numeric>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class TimeMap {
    struct Entry {
        int time;
        std::string value;
    };

    MyHashMap<std::string, std::vector<Entry>> map;

public:
    void set(const std::string& key, const std::string& value, int timestamp) {
        map[key].push_back(Entry{timestamp, value});
    }

    std::string get(const std::string& key, int timestamp) {
        const std::vector<Entry>* list = map.find(key);
        if (list == nullptr) return "";
        int lo = 0, hi = std::ssize(*list) - 1, found = -1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            if ((*list)[mid].time <= timestamp) {
                found = mid;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return found < 0 ? "" : (*list)[found].value;
    }
};
