#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class TimeMap {
    struct Entry {
        int timestamp;
        std::string value;
    };

    MyHashMap<std::string, std::vector<Entry>> entries;

public:
    void set(const std::string& key, const std::string& value, int timestamp) {
        entries[key].push_back(Entry{timestamp, value});
    }

    std::string get(const std::string& key, int timestamp) {
        std::vector<Entry> list = entries.getOrDefault(key, {});
        for (int i = std::ssize(list) - 1; i >= 0; --i)
            if (list[i].timestamp <= timestamp) return list[i].value;
        return "";
    }
};
