#pragma once

#include <iterator>
#include <string>
#include <vector>

class UniversalWords {
public:
    std::vector<std::string> wordSubsets(const std::vector<std::string>& words1,
                                         const std::vector<std::string>& words2) {
        std::vector<std::string> out;
        for (const std::string& a : words1) {
            bool universal = true;
            for (int i = 0; i < std::ssize(words2) && universal; ++i) universal = isSubset(words2[i], a);
            if (universal) out.push_back(a);
        }
        return out;
    }

private:
    bool isSubset(const std::string& b, const std::string& a) {
        std::vector<int> count(26);
        for (char c : a) ++count[c - 'a'];
        for (char c : b)
            if (--count[c - 'a'] < 0) return false;
        return true;
    }
};
