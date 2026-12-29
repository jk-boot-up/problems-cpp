#pragma once

#include <iterator>
#include <string>

class StringGameCharacter {
public:
    char kthCharacter(int k) {
        std::string word = std::string("a");
        while (std::ssize(word) < k) {
            for (int i = 0, n = std::ssize(word); i < n; ++i) {
                char c = word[i];
                word += c == 'z' ? 'a' : static_cast<char>(c + 1);
            }
        }
        return word[k - 1];
    }
};
