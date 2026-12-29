#pragma once

#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class OddString {
    struct Group {
        int count = 0;
        int lastIndex = 0;
    };

public:
    std::string oddString(const std::vector<std::string>& words) {
        MyHashMap<std::string, Group> groups;  // differences -> the words that have them
        for (int i = 0; i < std::ssize(words); ++i) {
            std::string key;
            for (int j = 1; j < std::ssize(words[i]); ++j) key += std::to_string(words[i][j] - words[i][j - 1]) + ",";
            Group& group = groups[key];
            ++group.count;
            group.lastIndex = i;
        }
        for (const auto& e : groups) {
            if (e.value.count == 1) return words[e.value.lastIndex];
        }
        throw std::invalid_argument("no odd word");
    }
};
