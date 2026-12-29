#pragma once

#include <string>
#include <vector>

#include "my_hash_map.hpp"

class GroupAnagrams {
public:
    std::vector<std::vector<std::string>> groupAnagrams(const std::vector<std::string>& strs) {
        MyHashMap<std::vector<int>, std::vector<std::string>> groups;  // letter counts -> words
        for (const std::string& s : strs) {
            std::vector<int> count(26);
            for (char c : s) ++count[c - 'a'];
            groups[count].push_back(s);
        }
        return groups.values();
    }
};
