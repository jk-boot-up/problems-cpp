#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class WordDictionary {
    MyHashMap<int, std::vector<std::string>> byLength;

public:
    void addWord(const std::string& word) { byLength[static_cast<int>(word.size())].push_back(word); }

    bool search(const std::string& word) {
        for (const std::string& candidate : byLength.getOrDefault(static_cast<int>(word.size()), {}))
            if (matches(word, candidate)) return true;
        return false;
    }

private:
    bool matches(const std::string& pattern, const std::string& word) {
        for (int i = 0; i < std::ssize(word); ++i)
            if (pattern[i] != '.' && pattern[i] != word[i]) return false;
        return true;
    }
};
