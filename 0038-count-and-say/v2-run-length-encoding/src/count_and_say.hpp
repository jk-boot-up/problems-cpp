#pragma once

#include <iterator>
#include <string>
#include <utility>

class CountAndSay {
public:
    std::string countAndSay(int n) {
        std::string s = "1";
        for (int k = 1; k < n; ++k) {
            std::string sb;
            for (int i = 0; i < std::ssize(s);) {
                int j = i;
                while (j < std::ssize(s) && s[j] == s[i]) ++j;
                sb += std::to_string(j - i);
                sb += s[i];
                i = j;
            }
            s = std::move(sb);
        }
        return s;
    }
};
