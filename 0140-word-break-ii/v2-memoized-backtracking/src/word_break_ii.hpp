#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class WordBreakII {
    MyHashMap<int, std::vector<std::string>> memo;
    MyHashSet<std::string> dict;

public:
    std::vector<std::string> wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        dict = {};
        for (const std::string& w : wordDict) dict.insert(w);
        return sentences(s, 0);
    }

private:
    std::vector<std::string> sentences(const std::string& s, int i) {
        const std::vector<std::string>* cached = memo.find(i);
        if (cached != nullptr) return *cached;
        std::vector<std::string> out;
        if (i == std::ssize(s)) out.push_back("");
        for (int j = i + 1; j <= std::ssize(s); ++j) {
            std::string word = s.substr(i, j - i);
            if (!dict.contains(word)) continue;
            for (const std::string& rest : sentences(s, j)) out.push_back(rest.empty() ? word : word + " " + rest);
        }
        memo[i] = out;
        return out;
    }
};
