#pragma once

#include <algorithm>
#include <climits>
#include <string>
#include <vector>

class CommonCharacters {
public:
    std::vector<std::string> commonChars(const std::vector<std::string>& words) {
        std::vector<int> common(26, INT_MAX);
        for (const std::string& w : words) {
            std::vector<int> count(26);
            for (char c : w) ++count[c - 'a'];
            for (int i = 0; i < 26; ++i) common[i] = std::min(common[i], count[i]);
        }
        std::vector<std::string> out;
        for (int i = 0; i < 26; ++i)
            for (int k = 0; k < common[i]; ++k) out.push_back(std::string(1, static_cast<char>('a' + i)));
        return out;
    }
};
