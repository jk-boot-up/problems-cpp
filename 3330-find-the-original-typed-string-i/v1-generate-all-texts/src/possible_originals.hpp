#pragma once

#include <iterator>
#include <string>

#include "my_hash_set.hpp"

class PossibleOriginals {
public:
    int possibleStringCount(const std::string& word) {
        MyHashSet<std::string> texts;
        texts.insert(word);
        for (int from = 0; from < std::ssize(word); ++from) {
            if (from > 0 && word[from] == word[from - 1]) continue;  // not the start of a group
            for (int to = from + 1; to < std::ssize(word) && word[to] == word[from]; ++to)
                texts.insert(word.substr(0, from) + word.substr(to));
        }
        return std::ssize(texts);
    }
};
