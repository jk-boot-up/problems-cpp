#pragma once

#include <set>
#include <string>

class Trie {
    std::set<std::string> words;

public:
    void insert(const std::string& word) { words.insert(word); }

    bool search(const std::string& word) { return words.contains(word); }

    bool startsWith(const std::string& prefix) {
        auto next = words.lower_bound(prefix);  // first word that is not smaller than the prefix
        return next != words.end() && next->starts_with(prefix);
    }
};
