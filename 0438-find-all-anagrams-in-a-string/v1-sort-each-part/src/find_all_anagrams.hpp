#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class FindAllAnagrams {
public:
    std::vector<int> findAnagrams(const std::string& s, const std::string& p) {
        std::string wanted = sorted(p);
        std::vector<int> out;
        for (int i = 0; i + std::ssize(p) <= std::ssize(s); ++i)
            if (sorted(s.substr(i, std::ssize(p))) == wanted) out.push_back(i);
        return out;
    }

private:
    std::string sorted(const std::string& text) {
        std::string letters = text;
        std::sort(letters.begin(), letters.end());
        return letters;
    }
};
