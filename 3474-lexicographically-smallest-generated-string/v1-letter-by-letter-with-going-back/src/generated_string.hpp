#pragma once

#include <algorithm>
#include <iterator>
#include <set>
#include <string>

class GeneratedString {
public:
    std::string generateString(const std::string& str1, const std::string& str2) {
        std::string word;
        return extend(word, str1, str2) ? word : "";
    }

private:
    bool extend(std::string& word, const std::string& str1, const std::string& str2) {
        int place = std::ssize(word), m = std::ssize(str2);
        if (place >= m) {
            int i = place - m;
            if ((word.substr(i) == str2) != (str1[i] == 'T')) return false;
        }
        if (place == std::ssize(str1) + m - 1) return true;
        std::set<char> letters = {'a', 'b'};
        for (int i = std::max(0, place - m + 1); i <= std::min(place, static_cast<int>(str1.size()) - 1); ++i)
            if (str1[i] == 'T') letters.insert(str2[place - i]);
        for (char c : letters) {
            word += c;
            if (extend(word, str1, str2)) return true;
            word.resize(place);
        }
        return false;
    }
};
