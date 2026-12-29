#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class BrowserHistory {
    std::vector<std::string> pages;
    int at = 0;
    int last = 0;

public:
    explicit BrowserHistory(const std::string& homepage) { pages.push_back(homepage); }

    void visit(const std::string& url) {
        last = ++at;
        if (at < std::ssize(pages)) pages[at] = url;
        else pages.push_back(url);
    }

    std::string back(int steps) {
        at = std::max(0, at - steps);
        return pages[at];
    }

    std::string forward(int steps) {
        at = std::min(last, at + steps);
        return pages[at];
    }
};
