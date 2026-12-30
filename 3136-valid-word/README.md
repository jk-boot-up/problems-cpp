# 3136. Valid Word

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-word/)

## Problem

A word is valid if it has at least 3 characters, contains only letters and digits, and has at least one vowel and at least one consonant (upper or lower case).

**Example**
```
"234Adas" → true
"b3"      → false
"a3$e"    → false
```

**Constraints**
* `1 <= word.length <= 20`, letters, digits, `@`, `#`, `$`

## Solutions

Each folder below is a separate, self-contained C++ project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own build files, README, tests and animation, and a step-by-step guide on how to run it
(`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-check-per-rule](v1-one-check-per-rule/README.md) | One check per rule | `O(n)` | `O(1)` | [▶ animation](v1-one-check-per-rule/animation/index.html) |
| [v2-one-pass-with-flags](v2-one-pass-with-flags/README.md) | One pass with flags | `O(n)` | `O(1)` | [▶ animation](v2-one-pass-with-flags/animation/index.html) |
