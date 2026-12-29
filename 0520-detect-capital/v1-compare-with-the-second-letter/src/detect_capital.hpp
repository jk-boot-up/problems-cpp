#pragma once

#include <cctype>
#include <iterator>
#include <string>

class DetectCapital {
public:
    bool detectCapitalUse(const std::string& word) {
        if (std::ssize(word) == 1) return true;
        bool upper = std::isupper(word[1]);
        if (upper && std::islower(word[0])) return false;
        for (int i = 2; i < std::ssize(word); ++i)
            if (std::isupper(word[i]) != upper) return false;
        return true;
    }
};
