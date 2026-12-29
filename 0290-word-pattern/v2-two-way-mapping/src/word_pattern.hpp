#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "string_utils.hpp"

class WordPattern {
public:
    bool wordPattern(const std::string& pattern, const std::string& s) {
        std::vector<std::string> words = split(s, ' ');
        if (words.size() != pattern.size()) return false;
        MyHashMap<char, std::string> letterToWord;
        MyHashMap<std::string, char> wordToLetter;
        for (int i = 0; i < std::ssize(words); ++i) {
            char c = pattern[i];
            const std::string& w = words[i];
            letterToWord.putIfAbsent(c, w);
            wordToLetter.putIfAbsent(w, c);
            if (letterToWord.at(c) != w || wordToLetter.at(w) != c) return false;
        }
        return true;
    }
};
