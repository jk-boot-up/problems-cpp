#pragma once

#include <optional>
#include <stack>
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
    /** A position in one list: the item to read next, and where the list ends. */
    struct Cursor {
        const NestedInteger* at;
        const NestedInteger* end;
    };

    std::stack<Cursor> stack;
    std::optional<int> ready;

public:
    /** The list must outlive the iterator. */
    explicit NestedIterator(const std::vector<NestedInteger>& nestedList) { open(nestedList); }

    bool hasNext() {
        while (!ready && !stack.empty()) {
            Cursor& top = stack.top();
            if (top.at == top.end) {
                stack.pop();
                continue;
            }
            const NestedInteger& item = *top.at++;
            if (item.isInteger()) ready = item.getInteger();
            else open(item.getList());
        }
        return ready.has_value();
    }

    int next() {
        if (!hasNext()) throw std::out_of_range("no more elements");
        int v = *ready;
        ready.reset();
        return v;
    }

private:
    void open(const std::vector<NestedInteger>& list) { stack.push({list.data(), list.data() + list.size()}); }
};
