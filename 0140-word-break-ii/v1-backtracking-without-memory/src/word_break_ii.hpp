#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"
#include "string_utils.hpp"

class WordBreakII {
public:
    std::vector<std::string> wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        MyHashSet<std::string> words;
        for (const std::string& word : wordDict) words.insert(word);
        std::vector<std::string> out;
        std::vector<std::string> sentence;
        split(s, 0, words, sentence, out);
        return out;
    }

private:
    void split(const std::string& s, int from, const MyHashSet<std::string>& words, std::vector<std::string>& sentence,
               std::vector<std::string>& out) {
        if (from == std::ssize(s)) {
            out.push_back(join(sentence, " "));
            return;
        }
        for (int to = from + 1; to <= std::ssize(s); ++to) {
            std::string word = s.substr(from, to - from);
            if (!words.contains(word)) continue;
            sentence.push_back(word);
            split(s, to, words, sentence, out);
            sentence.pop_back();
        }
    }
};
