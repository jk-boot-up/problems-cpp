#pragma once

#include <cctype>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class MostCommonWord {
public:
    std::string mostCommonWord(const std::string& paragraph, const std::vector<std::string>& banned) {
        MyHashSet<std::string> skip;
        for (const std::string& b : banned) skip.insert(b);
        MyHashMap<std::string, int> count;
        std::string word;
        std::string best = "";
        for (char c : paragraph + ".") {
            if (std::isalpha(c)) {
                word += static_cast<char>(std::tolower(c));
                continue;
            }
            std::string w = word;
            word.clear();
            if (w.empty() || skip.contains(w)) continue;
            if ((++count[w]) > count.getOrDefault(best, 0)) best = w;
        }
        return best;
    }
};
