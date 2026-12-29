#pragma once

#include <cctype>
#include <iterator>
#include <string>

class DetectCapital {
public:
    bool detectCapitalUse(const std::string& word) {
        int capitals = 0;
        for (char c : word)
            if (std::isupper(c)) ++capitals;
        return capitals == 0 || capitals == std::ssize(word) || (capitals == 1 && std::isupper(word[0]));
    }
};
