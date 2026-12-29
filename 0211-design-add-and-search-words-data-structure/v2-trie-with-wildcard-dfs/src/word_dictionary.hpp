#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordDictionary {
    struct Node {
        std::vector<Node*> children = std::vector<Node*>(26);
        bool end = false;
    };

    Node* root = new Node();

public:
    void addWord(const std::string& word) {
        Node* n = root;
        for (char c : word) {
            int i = c - 'a';
            if (n->children[i] == nullptr) n->children[i] = new Node();
            n = n->children[i];
        }
        n->end = true;
    }

    bool search(const std::string& word) { return search(word, 0, root); }

private:
    bool search(const std::string& word, int i, Node* n) {
        if (i == std::ssize(word)) return n->end;
        char c = word[i];
        if (c == '.') {
            for (Node* child : n->children) {
                if (child != nullptr && search(word, i + 1, child)) return true;
            }
            return false;
        }
        Node* child = n->children[c - 'a'];
        return child != nullptr && search(word, i + 1, child);
    }
};
