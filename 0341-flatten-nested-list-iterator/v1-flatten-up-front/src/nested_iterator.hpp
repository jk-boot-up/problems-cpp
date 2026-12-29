#pragma once

#include <iterator>
#include <optional>
#include <stdexcept>
#include <utility>
#include <vector>

/** Given by LeetCode: either one integer or a list of nested integers. */
class NestedInteger {
    std::optional<int> value;
    std::vector<NestedInteger> items;

public:
    static NestedInteger of(int value) {
        NestedInteger n;
        n.value = value;
        return n;
    }

    static NestedInteger list(std::vector<NestedInteger> items) {
        NestedInteger n;
        n.items = std::move(items);
        return n;
    }

    bool isInteger() const { return value.has_value(); }

    int getInteger() const { return *value; }

    const std::vector<NestedInteger>& getList() const { return items; }
};

class NestedIterator {
    std::vector<int> flat;
    int pos = 0;

public:
    explicit NestedIterator(const std::vector<NestedInteger>& nestedList) { flatten(nestedList); }

    bool hasNext() const { return pos < std::ssize(flat); }

    int next() {
        if (!hasNext()) throw std::out_of_range("no more elements");
        return flat[pos++];
    }

private:
    void flatten(const std::vector<NestedInteger>& list) {
        for (const NestedInteger& item : list) {
            if (item.isInteger()) flat.push_back(item.getInteger());
            else flatten(item.getList());
        }
    }
};
