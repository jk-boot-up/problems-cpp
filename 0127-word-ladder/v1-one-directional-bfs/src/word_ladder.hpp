#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class WordLadder {
public:
    int ladderLength(const std::string& beginWord, const std::string& endWord,
                     const std::vector<std::string>& wordList) {
        MyHashSet<std::string> words;
        for (const std::string& w : wordList) words.insert(w);
        if (!words.contains(endWord)) return 0;
        std::queue<std::string> queue;
        queue.push(beginWord);
        for (int length = 1; !queue.empty(); ++length) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::string w = std::move(queue.front());
                queue.pop();
                if (w == endWord) return length;
                std::string chars = w;
                for (int i = 0; i < std::ssize(chars); ++i) {
                    char original = chars[i];
                    for (char c = 'a'; c <= 'z'; ++c) {
                        chars[i] = c;
                        std::string candidate = chars;
                        if (words.erase(candidate)) queue.push(candidate);
                    }
                    chars[i] = original;
                }
            }
        }
        return 0;
    }
};
