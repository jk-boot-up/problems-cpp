#pragma once

#include <algorithm>
#include <string>
#include <vector>

class UniversalWords {
public:
    std::vector<std::string> wordSubsets(const std::vector<std::string>& words1,
                                         const std::vector<std::string>& words2) {
        std::vector<int> needed(26);
        for (const std::string& b : words2) {
            std::vector<int> count = this->count(b);
            for (int c = 0; c < 26; ++c) needed[c] = std::max(needed[c], count[c]);
        }
        std::vector<std::string> out;
        for (const std::string& a : words1)
            if (covers(this->count(a), needed)) out.push_back(a);
        return out;
    }

private:
    std::vector<int> count(const std::string& word) {
        std::vector<int> count(26);
        for (char c : word) ++count[c - 'a'];
        return count;
    }

    bool covers(const std::vector<int>& count, const std::vector<int>& needed) {
        for (int c = 0; c < 26; ++c)
            if (count[c] < needed[c]) return false;
        return true;
    }
};
