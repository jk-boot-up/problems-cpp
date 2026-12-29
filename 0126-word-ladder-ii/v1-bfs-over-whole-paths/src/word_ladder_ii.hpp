#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class WordLadderII {
public:
    std::vector<std::vector<std::string>> findLadders(const std::string& beginWord, const std::string& endWord,
                                                      const std::vector<std::string>& wordList) {
        std::vector<std::string> unused = wordList;
        std::erase(unused, beginWord);
        std::vector<std::vector<std::string>> level = {std::vector<std::string>{beginWord}}, ladders;
        while (!level.empty() && ladders.empty()) {
            std::vector<std::vector<std::string>> next;
            MyHashSet<std::string> used;
            for (const std::vector<std::string>& path : level) {
                for (const std::string& w : unused) {
                    if (!oneApart(path.back(), w)) continue;
                    std::vector<std::string> longer = path;
                    longer.push_back(w);
                    used.insert(w);
                    next.push_back(longer);
                    if (w == endWord) ladders.push_back(longer);
                }
            }
            std::erase_if(unused, [&](const std::string& w) { return used.contains(w); });
            level = std::move(next);
        }
        return ladders;
    }

private:
    bool oneApart(const std::string& a, const std::string& b) {
        int diff = 0;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] != b[i]) ++diff;
        }
        return diff == 1;
    }
};
