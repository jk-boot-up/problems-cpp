#pragma once

#include <iterator>
#include <string>

class RemoveAdjacentDuplicates {
public:
    std::string removeDuplicates(const std::string& s) {
        std::string text = s;
        int i = 1;
        while (i < std::ssize(text)) {
            if (text[i] == text[i - 1]) {
                text.erase(i - 1, i + 1 - (i - 1));
                i = 1;
            } else {
                ++i;
            }
        }
        return text;
    }
};
