#pragma once

#include <string>

class SmallestLetterGreaterThanTarget {
public:
    char nextGreatestLetter(const std::string& letters, char target) {
        for (char c : letters)
            if (c > target) return c;
        return letters[0];
    }
};
