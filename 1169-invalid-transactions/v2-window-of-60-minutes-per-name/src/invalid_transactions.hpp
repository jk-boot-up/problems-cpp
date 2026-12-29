#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "string_utils.hpp"

class InvalidTransactions {
    struct Entry {
        std::string line;
        int time;
        int amount;
        std::string city;
    };

public:
    std::vector<std::string> invalidTransactions(const std::vector<std::string>& transactions) {
        MyHashMap<std::string, std::vector<Entry>> byName;
        for (const std::string& line : transactions) {
            std::vector<std::string> p = split(line, ',');
            byName[p[0]].push_back(Entry{line, std::stoi(p[1]), std::stoi(p[2]), p[3]});
        }
        std::vector<std::string> invalid;
        for (std::vector<Entry> list : byName.values()) {
            std::stable_sort(list.begin(), list.end(), [](const Entry& a, const Entry& b) { return a.time < b.time; });
            MyHashMap<std::string, int> cities;
            int from = 0, to = 0;
            for (const Entry& e : list) {
                while (to < std::ssize(list) && list[to].time <= e.time + 60) ++cities[list[to++].city];
                for (; list[from].time < e.time - 60; ++from)
                    if ((--cities[list[from].city]) == 0) cities.erase(list[from].city);
                if (e.amount > 1000 || std::ssize(cities) > 1) invalid.push_back(e.line);
            }
        }
        return invalid;
    }
};
