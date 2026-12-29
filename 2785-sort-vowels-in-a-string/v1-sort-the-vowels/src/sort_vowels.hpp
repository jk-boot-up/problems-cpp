#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class SortVowels {
public:
    std::string sortVowels(const std::string& s) {
        std::string out = s;
        std::string vowels(out.size(), '\0');
        int size = 0, next = 0;
        for (char c : out)
            if (isVowel(c)) vowels[size++] = c;
        std::sort(vowels.begin(), vowels.begin() + size);
        for (int i = 0; i < std::ssize(out); ++i)
            if (isVowel(out[i])) out[i] = vowels[next++];
        return out;
    }

private:
    bool isVowel(char c) { return static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0; }
};
