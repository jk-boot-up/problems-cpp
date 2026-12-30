#pragma once

#include <array>
#include <iterator>
#include <memory>
#include <string>
#include <vector>

class WordsInWords {
    struct Node {
        std::array<std::unique_ptr<Node>, 26> next;
        int visits = 0;
    };

public:
    std::vector<std::string> stringMatching(const std::vector<std::string>& words) {
        Node root;
        for (const std::string& word : words) {
            for (int from = 0; from < std::ssize(word); ++from) {
                Node* node = &root;
                for (int i = from; i < std::ssize(word); ++i) {
                    std::unique_ptr<Node>& next = node->next[word[i] - 'a'];
                    if (next == nullptr) next = std::make_unique<Node>();
                    node = next.get();
                    ++node->visits;
                }
            }
        }
        std::vector<std::string> out;
        for (const std::string& word : words) {
            Node* node = &root;
            for (char c : word) node = node->next[c - 'a'].get();
            if (node->visits > 1) out.push_back(word);
        }
        return out;
    }
};
