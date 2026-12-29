#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordsInWords {
    struct Node {
        std::vector<Node*> next = std::vector<Node*>(26);
        int visits = 0;
    };

public:
    std::vector<std::string> stringMatching(const std::vector<std::string>& words) {
        Node* root = new Node();
        for (const std::string& word : words) {
            for (int from = 0; from < std::ssize(word); ++from) {
                Node* node = root;
                for (int i = from; i < std::ssize(word); ++i) {
                    int c = word[i] - 'a';
                    if (node->next[c] == nullptr) node->next[c] = new Node();
                    node = node->next[c];
                    ++node->visits;
                }
            }
        }
        std::vector<std::string> out;
        for (const std::string& word : words) {
            Node* node = root;
            for (char c : word) node = node->next[c - 'a'];
            if (node->visits > 1) out.push_back(word);
        }
        return out;
    }
};
