#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class UncommonSubstring {
public:
    std::vector<std::string> shortestSubstrings(const std::vector<std::string>& arr) {
        MyHashMap<std::string, int> words;
        for (const std::string& word : arr) {
            MyHashSet<std::string> own;
            for (int i = 0; i < std::ssize(word); ++i)
                for (int j = i + 1; j <= std::ssize(word); ++j)
                    if (own.insert(word.substr(i, j - i))) ++words[word.substr(i, j - i)];
        }
        std::vector<std::string> out(arr.size());
        for (int w = 0; w < std::ssize(arr); ++w) out[w] = shortest(arr[w], words);
        return out;
    }

private:
    std::string shortest(const std::string& word, const MyHashMap<std::string, int>& words) {
        for (int length = 1; length <= std::ssize(word); ++length) {
            std::string best = "";
            for (int i = 0; i + length <= std::ssize(word); ++i) {
                std::string part = word.substr(i, length);
                if (words.at(part) == 1 && (best.empty() || part.compare(best) < 0)) best = part;
            }
            if (!best.empty()) return best;
        }
        return "";
    }
};
