#pragma once

#include <iterator>
#include <string>
#include <vector>

class SortVowels {
public:
    std::string sortVowels(const std::string& s) {
        std::string vowels = "AEIOUaeiou";
        std::vector<int> count(10);
        for (char c : s)
            if (static_cast<int>(vowels.find(c)) >= 0) ++count[static_cast<int>(vowels.find(c))];
        std::string out = s;
        int next = 0;
        for (int i = 0; i < std::ssize(out); ++i) {
            if (static_cast<int>(vowels.find(out[i])) < 0) continue;
            while (count[next] == 0) ++next;
            out[i] = vowels[next];
            --count[next];
        }
        return out;
    }
};
