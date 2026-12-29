#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class WordLadder {
public:
    int ladderLength(const std::string& beginWord, const std::string& endWord,
                     const std::vector<std::string>& wordList) {
        MyHashSet<std::string> words;
        for (const std::string& w : wordList) words.insert(w);
        if (!words.contains(endWord)) return 0;
        MyHashSet<std::string> front;
        MyHashSet<std::string> back;
        front.insert(beginWord);
        back.insert(endWord);
        words.erase(beginWord);
        words.erase(endWord);
        for (int length = 2; !front.empty(); ++length) {
            if (std::ssize(front) > std::ssize(back)) {
                MyHashSet<std::string> t = front;
                front = back;
                back = t;
            }
            MyHashSet<std::string> next;
            for (const std::string& w : front) {
                std::string chars = w;
                for (int i = 0; i < std::ssize(chars); ++i) {
                    char original = chars[i];
                    for (char c = 'a'; c <= 'z'; ++c) {
                        chars[i] = c;
                        std::string candidate = chars;
                        if (back.contains(candidate)) return length;
                        if (words.erase(candidate)) next.insert(candidate);
                    }
                    chars[i] = original;
                }
            }
            front = next;
        }
        return 0;
    }
};
