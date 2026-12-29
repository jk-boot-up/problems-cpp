#pragma once

#include <algorithm>
#include <string>
#include <vector>

class FrequencySort {
public:
    std::string frequencySort(const std::string& s) {
        std::vector<int> count(128);
        std::vector<char> letters;
        for (char c : s) {
            ++count[c];
            letters.push_back(c);
        }
        std::stable_sort(letters.begin(), letters.end(),
                         [&](char a, char b) { return count[a] != count[b] ? count[b] < count[a] : a < b; });
        std::string out;
        for (char c : letters) out += c;
        return out;
    }
};
