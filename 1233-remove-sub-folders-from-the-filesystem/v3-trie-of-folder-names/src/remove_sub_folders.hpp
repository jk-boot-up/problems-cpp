#pragma once

#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "string_utils.hpp"

class RemoveSubFolders {
    struct Node {
        MyHashMap<std::string, Node*> children;
        std::string path;  // empty unless a folder ends here
    };

public:
    std::vector<std::string> removeSubfolders(const std::vector<std::string>& folder) {
        Node* root = new Node();
        for (const std::string& f : folder) {
            Node* at = root;
            for (const std::string& name : split(f.substr(1), '/')) {
                Node*& child = at->children[name];
                if (child == nullptr) child = new Node();
                at = child;
            }
            at->path = f;
        }
        std::vector<std::string> out;
        collect(root, out);
        return out;
    }

private:
    void collect(Node* node, std::vector<std::string>& out) {
        if (!node->path.empty()) {
            out.push_back(node->path);
            return;
        }
        for (const auto& child : node->children) collect(child.value, out);
    }
};
