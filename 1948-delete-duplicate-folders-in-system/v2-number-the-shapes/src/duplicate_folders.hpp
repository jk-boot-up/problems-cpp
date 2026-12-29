#pragma once

#include <map>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class DuplicateFolders {
    struct Folder {
        std::map<std::string, Folder> children;
        int shape = 0;
    };

    MyHashMap<std::string, int> shapes;
    MyHashMap<int, int> count;

public:
    std::vector<std::vector<std::string>> deleteDuplicateFolder(const std::vector<std::vector<std::string>>& paths) {
        Folder root;
        for (const std::vector<std::string>& path : paths) {
            Folder* folder = &root;
            for (const std::string& name : path) folder = &folder->children[name];
        }
        number(root);
        std::vector<std::vector<std::string>> kept;
        std::vector<std::string> path;
        collect(root, path, kept);
        return kept;
    }

private:
    /** Gives folders with equal content the same number and counts how often each number occurs. */
    void number(Folder& folder) {
        if (folder.children.empty()) return;
        std::string key;
        for (auto& [name, child] : folder.children) {
            number(child);
            key += name + std::to_string(child.shape) + "/";
        }
        shapes.putIfAbsent(key, static_cast<int>(shapes.size()) + 1);
        folder.shape = shapes.at(key);
        ++count[folder.shape];
    }

    void collect(const Folder& folder, std::vector<std::string>& path, std::vector<std::vector<std::string>>& kept) {
        for (const auto& [name, child] : folder.children) {
            if (count.getOrDefault(child.shape, 0) > 1) continue;
            path.push_back(name);
            kept.push_back(path);
            collect(child, path, kept);
            path.pop_back();
        }
    }
};
