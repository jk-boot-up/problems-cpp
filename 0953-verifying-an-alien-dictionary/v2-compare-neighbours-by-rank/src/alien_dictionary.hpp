#pragma once

#include <iterator>
#include <string>
#include <vector>

class AlienDictionary {
public:
    bool isAlienSorted(const std::vector<std::string>& words, const std::string& order) {
        std::vector<int> rank(26);
        for (int i = 0; i < 26; ++i) rank[order[i] - 'a'] = i;
        for (int w = 1; w < std::ssize(words); ++w) {
            const std::string& a = words[w - 1];
            const std::string& b = words[w];
            int i = 0;
            while (i < std::ssize(a) && i < std::ssize(b) && a[i] == b[i]) ++i;
            if (i == std::ssize(a)) continue;
            if (i == std::ssize(b) || rank[a[i] - 'a'] > rank[b[i] - 'a']) return false;
        }
        return true;
    }
};
