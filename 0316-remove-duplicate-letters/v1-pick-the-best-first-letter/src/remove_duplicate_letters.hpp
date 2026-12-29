#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class RemoveDuplicateLetters {
public:
    std::string removeDuplicateLetters(std::string s) {
        std::string out;
        while (!s.empty()) {
            std::vector<int> left(128);
            for (char c : s) ++left[c];
            int best = 0;
            for (int i = 0; i < std::ssize(s); ++i) {
                if (s[i] < s[best]) best = i;
                if (--left[s[i]] == 0) break;
            }
            char c = s[best];
            out += c;
            s = replaceAll(s.substr(best + 1), std::string(1, c), "");
        }
        return out;
    }
};
