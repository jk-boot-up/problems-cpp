#pragma once

#include <string>
#include <vector>

class Trie {
    struct Node {
        std::vector<Node*> children = std::vector<Node*>(26);
        bool end = false;
    };

    Node* root = new Node();

public:
    void insert(const std::string& word) {
        Node* n = root;
        for (char c : word) {
            int i = c - 'a';
            if (n->children[i] == nullptr) n->children[i] = new Node();
            n = n->children[i];
        }
        n->end = true;
    }

    bool search(const std::string& word) {
        Node* n = walk(word);
        return n != nullptr && n->end;
    }

    bool startsWith(const std::string& prefix) { return walk(prefix) != nullptr; }

private:
    Node* walk(const std::string& s) {
        Node* n = root;
        for (char c : s) {
            n = n->children[c - 'a'];
            if (n == nullptr) return nullptr;
        }
        return n;
    }
};
