#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MergeStringsAlternately {
public:
    std::string mergeAlternately(const std::string& word1, const std::string& word2) {
        std::string sb;
        for (int i = 0; i < std::max(static_cast<int>(word1.size()), static_cast<int>(word2.size())); ++i) {
            if (i < std::ssize(word1)) sb += word1[i];
            if (i < std::ssize(word2)) sb += word2[i];
        }
        return sb;
    }
};
