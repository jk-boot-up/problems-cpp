#pragma once

#include <string>
#include <vector>

class EquationsPossible {
public:
    bool equationsPossible(const std::vector<std::string>& equations) {
        std::vector<int> parent(26);
        for (int i = 0; i < 26; ++i) parent[i] = i;
        for (const std::string& e : equations)
            if (e[1] == '=') parent[find(parent, e[0] - 'a')] = find(parent, e[3] - 'a');
        for (const std::string& e : equations)
            if (e[1] == '!' && find(parent, e[0] - 'a') == find(parent, e[3] - 'a')) return false;
        return true;
    }

private:
    int find(std::vector<int>& parent, int x) { return parent[x] == x ? x : (parent[x] = find(parent, parent[x])); }
};
