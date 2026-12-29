#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MergeStringsAlternately {
public:
    std::string mergeAlternately(const std::string& word1, const std::string& word2) {
        std::string out;
        for (int i = 0; i < std::max(static_cast<int>(word1.size()), static_cast<int>(word2.size())); ++i) {
            if (i < std::ssize(word1)) out += word1[i];
            if (i < std::ssize(word2)) out += word2[i];
        }
        return out;
    }
};
