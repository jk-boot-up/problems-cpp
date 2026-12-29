#pragma once

#include <iterator>
#include <map>
#include <string>
#include <vector>

#include "string_utils.hpp"

class SubdomainVisits {
    struct Node {
        std::map<std::string, Node> children;
        int visits = 0;
    };

public:
    std::vector<std::string> subdomainVisits(const std::vector<std::string>& cpdomains) {
        Node root;
        for (const std::string& entry : cpdomains) {
            std::vector<std::string> parts = split(replaceAll(entry, " ", "."), '.');  // count, then the names
            Node* node = &root;
            for (int i = std::ssize(parts) - 1; i > 0; --i) {
                node = &node->children[parts[i]];
                node->visits += std::stoi(parts[0]);
            }
        }
        std::vector<std::string> out;
        collect(root, "", out);
        return out;
    }

private:
    void collect(const Node& node, const std::string& domain, std::vector<std::string>& out) {
        for (const auto& [part, child] : node.children) {
            std::string name = part + domain;
            out.push_back(std::to_string(child.visits) + " " + name);
            collect(child, "." + name, out);
        }
    }
};
