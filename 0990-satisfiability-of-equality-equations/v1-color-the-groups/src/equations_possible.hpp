#pragma once

#include <string>
#include <vector>

class EquationsPossible {
public:
    bool equationsPossible(const std::vector<std::string>& equations) {
        std::vector<std::vector<int>> next(26);
        for (const std::string& e : equations) {
            if (e[1] == '!') continue;
            next[e[0] - 'a'].push_back(e[3] - 'a');
            next[e[3] - 'a'].push_back(e[0] - 'a');
        }
        std::vector<int> color(26);
        for (int i = 0; i < 26; ++i) paint(next, color, i, i + 1);
        for (const std::string& e : equations)
            if (e[1] == '!' && color[e[0] - 'a'] == color[e[3] - 'a']) return false;
        return true;
    }

private:
    void paint(const std::vector<std::vector<int>>& next, std::vector<int>& color, int node, int c) {
        if (color[node] != 0) return;
        color[node] = c;
        for (int to : next[node]) paint(next, color, to, c);
    }
};
