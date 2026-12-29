#pragma once

#include <algorithm>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class GroupAnagrams {
public:
    std::vector<std::vector<std::string>> groupAnagrams(const std::vector<std::string>& strs) {
        MyHashMap<std::string, std::vector<std::string>> groups;
        for (const std::string& s : strs) {
            std::string key = s;
            std::sort(key.begin(), key.end());
            groups[key].push_back(s);
        }
        return groups.values();
    }
};
