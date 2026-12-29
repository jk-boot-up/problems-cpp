#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class LongestStringChain {
public:
    int longestStrChain(const std::vector<std::string>& words) {
        std::vector<std::string> w = words;
        std::stable_sort(w.begin(), w.end(),
                         [](const std::string& a, const std::string& b) { return a.size() < b.size(); });
        MyHashMap<std::string, int> chain;
        int best = 0;
        for (const std::string& s : w) {
            int len = 1;
            for (int i = 0; i < std::ssize(s); ++i)
                len = std::max(len, chain.getOrDefault(s.substr(0, i) + s.substr(i + 1), 0) + 1);
            chain[s] = len;
            best = std::max(best, len);
        }
        return best;
    }
};
