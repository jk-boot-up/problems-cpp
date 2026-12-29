#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class SubstringConcatenation {
public:
    std::vector<int> findSubstring(const std::string& s, const std::vector<std::string>& words) {
        std::vector<int> out;
        int L = std::ssize(words[0]), k = std::ssize(words);
        MyHashMap<std::string, int> need;
        for (const std::string& w : words) ++need[w];
        for (int i = 0; i + k * L <= std::ssize(s); ++i) {
            MyHashMap<std::string, int> seen;
            int j = 0;
            for (; j < k; ++j) {
                std::string w = s.substr(i + j * L, L);
                if ((++seen[w]) > need.getOrDefault(w, 0)) break;
            }
            if (j == k) out.push_back(i);
        }
        return out;
    }
};
