#pragma once

#include <array>
#include <memory>
#include <string>

class Trie {
    struct Node {
        std::array<std::unique_ptr<Node>, 26> children;
        bool end = false;
    };

    Node root;

public:
    void insert(const std::string& word) {
        Node* n = &root;
        for (char c : word) {
            std::unique_ptr<Node>& child = n->children[c - 'a'];
            if (child == nullptr) child = std::make_unique<Node>();
            n = child.get();
        }
        n->end = true;
    }

    bool search(const std::string& word) const {
        const Node* n = walk(word);
        return n != nullptr && n->end;
    }

    bool startsWith(const std::string& prefix) const { return walk(prefix) != nullptr; }

private:
    const Node* walk(const std::string& s) const {
        const Node* n = &root;
        for (char c : s) {
            n = n->children[c - 'a'].get();
            if (n == nullptr) return nullptr;
        }
        return n;
    }
};
