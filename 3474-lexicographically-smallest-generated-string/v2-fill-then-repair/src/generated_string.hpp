#pragma once

#include <iterator>
#include <string>
#include <vector>

class GeneratedString {
public:
    std::string generateString(const std::string& str1, const std::string& str2) {
        int n = std::ssize(str1), m = std::ssize(str2);
        std::string word(n + m - 1, '\0');
        for (int i = 0; i < n; ++i) {
            if (str1[i] == 'F') continue;
            for (int j = 0; j < m; ++j) {
                if (word[i + j] != 0 && word[i + j] != str2[j]) return "";
                word[i + j] = str2[j];
            }
        }
        std::vector<bool> free(word.size());
        for (int i = 0; i < std::ssize(word); ++i) {
            free[i] = word[i] == 0;
            if (free[i]) word[i] = 'a';
        }
        for (int i = 0; i < n; ++i) {
            if (str1[i] == 'T' || word.substr(i, m) != str2) continue;
            int j = i + m - 1;
            while (j >= i && !free[j]) --j;
            if (j < i) return "";
            word[j] = 'b';
            free[j] = false;
        }
        return word;
    }
};
