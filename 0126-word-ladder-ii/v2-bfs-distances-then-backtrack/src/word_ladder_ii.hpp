#pragma once

#include <deque>
#include <iterator>
#include <queue>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class WordLadderII {
public:
    std::vector<std::vector<std::string>> findLadders(const std::string& beginWord, const std::string& endWord,
                                                      const std::vector<std::string>& wordList) {
        MyHashSet<std::string> words;
        for (const std::string& w : wordList) words.insert(w);
        std::vector<std::vector<std::string>> ladders;
        if (!words.contains(endWord)) return ladders;
        words.insert(beginWord);
        MyHashMap<std::string, int> dist;
        dist[beginWord] = 0;
        std::queue<std::string> queue;
        queue.push(beginWord);
        while (!queue.empty() && !dist.contains(endWord)) {
            std::string w = queue.front();
            queue.pop();
            for (const std::string& next : neighbours(w, words)) {
                if (dist.putIfAbsent(next, dist.at(w) + 1)) queue.push(next);
            }
        }
        std::deque<std::string> path = {endWord};
        if (dist.contains(endWord)) walkBack(endWord, dist, words, path, ladders);
        return ladders;
    }

private:
    void walkBack(const std::string& word, const MyHashMap<std::string, int>& dist, const MyHashSet<std::string>& words,
                  std::deque<std::string>& path, std::vector<std::vector<std::string>>& out) {
        int d = dist.at(word);
        if (d == 0) {
            out.emplace_back(path.begin(), path.end());
            return;
        }
        for (const std::string& prev : neighbours(word, words)) {
            if (dist.getOrDefault(prev, -1) != d - 1) continue;
            path.push_front(prev);
            walkBack(prev, dist, words, path, out);
            path.pop_front();
        }
    }

    std::vector<std::string> neighbours(const std::string& word, const MyHashSet<std::string>& words) {
        std::vector<std::string> out;
        std::string c = word;
        for (int i = 0; i < std::ssize(c); ++i) {
            char old = c[i];
            for (char x = 'a'; x <= 'z'; ++x) {
                if (x == old) continue;
                c[i] = x;
                if (words.contains(c)) out.push_back(c);
            }
            c[i] = old;
        }
        return out;
    }
};
