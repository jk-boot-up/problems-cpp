#pragma once

#include <array>
#include <iterator>
#include <memory>
#include <string>

class WordDictionary {
    struct Node {
        std::array<std::unique_ptr<Node>, 26> children;
        bool end = false;
    };

    Node root;

public:
    void addWord(const std::string& word) {
        Node* n = &root;
        for (char c : word) {
            std::unique_ptr<Node>& child = n->children[c - 'a'];
            if (child == nullptr) child = std::make_unique<Node>();
            n = child.get();
        }
        n->end = true;
    }

    bool search(const std::string& word) const { return search(word, 0, root); }

private:
    bool search(const std::string& word, int i, const Node& n) const {
        if (i == std::ssize(word)) return n.end;
        char c = word[i];
        if (c == '.') {
            for (const std::unique_ptr<Node>& child : n.children) {
                if (child != nullptr && search(word, i + 1, *child)) return true;
            }
            return false;
        }
        const std::unique_ptr<Node>& child = n.children[c - 'a'];
        return child != nullptr && search(word, i + 1, *child);
    }
};
