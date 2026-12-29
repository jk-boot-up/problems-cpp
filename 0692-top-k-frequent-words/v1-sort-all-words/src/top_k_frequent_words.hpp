#pragma once

#include <algorithm>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class TopKFrequentWords {
public:
    std::vector<std::string> topKFrequent(const std::vector<std::string>& words, int k) {
        MyHashMap<std::string, int> count;
        for (const std::string& word : words) ++count[word];
        std::vector<std::string> unique = count.keys();
        std::sort(unique.begin(), unique.end(), [&](const std::string& a, const std::string& b) {
            int ca = count.at(a), cb = count.at(b);
            return ca != cb ? ca > cb : a < b;
        });
        unique.resize(k);
        return unique;
    }
};
