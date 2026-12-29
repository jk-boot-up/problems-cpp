#pragma once

#include <map>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class DuplicateFolders {
    struct Folder {
        std::map<std::string, Folder> children;
        std::string text;
    };

    MyHashMap<std::string, int> count;

public:
    std::vector<std::vector<std::string>> deleteDuplicateFolder(const std::vector<std::vector<std::string>>& paths) {
        Folder root;
        for (const std::vector<std::string>& path : paths) {
            Folder* folder = &root;
            for (const std::string& name : path) folder = &folder->children[name];
        }
        write(root);
        std::vector<std::vector<std::string>> kept;
        std::vector<std::string> path;
        collect(root, path, kept);
        return kept;
    }

private:
    /** Writes the content of the folder as text and counts how often each text occurs. */
    void write(Folder& folder) {
        if (folder.children.empty()) return;
        for (auto& [name, child] : folder.children) {
            write(child);
            folder.text += name + "(" + child.text + ")";
        }
        ++count[folder.text];
    }

    void collect(const Folder& folder, std::vector<std::string>& path, std::vector<std::vector<std::string>>& kept) {
        for (const auto& [name, child] : folder.children) {
            if (count.getOrDefault(child.text, 0) > 1) continue;
            path.push_back(name);
            kept.push_back(path);
            collect(child, path, kept);
            path.pop_back();
        }
    }
};
