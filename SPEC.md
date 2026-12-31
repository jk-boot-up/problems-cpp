# Specification: LeetCode problem collection in C++

What every problem in this repository must contain, and how the collection is kept. New problems follow the same rules as existing ones.

## 1. Scope

* 1,100 problems, the same ones as in the Java collection (`problems/gradle-java`).
* A problem is never added twice.
* New problems are chosen by **what companies ask**: the problems asked by the most companies come first.
* Only algorithm problems that can be solved in C++ and are free to read on LeetCode. No SQL, shell, JavaScript or Pandas exercises.

## 2. One problem

Each problem has its own folder, `NNNN-slug/`, with a README holding the statement, examples, constraints and a table of its approaches.

### Approaches (v1, v2, v3 …)

* Different solutions are separate variants, ordered from the simplest to the most efficient, at most five.
* A second variant is added wherever a genuinely different approach exists. Variants are not invented just to have more of them.
* Every variant is a standalone C++ project: solution, tests, README, guide on how to run it, animation, `Makefile` and `CMakeLists.txt`.

### Code

* C++20 with nothing but the standard library. It compiles without warnings with `-Wall -Wextra`.
* The solution is a class in one header, `src/`, with the method names of LeetCode.
* Solutions do not use `std::unordered_map` or `std::unordered_set`; they use the hand-written `MyHashMap` and `MyHashSet`.
* No undefined behaviour: arithmetic that can overflow uses `long long` or unsigned numbers, and the tests pass under the address and
  undefined behaviour sanitizers (`make sanitize`).
* **No memory leaks.** A class that creates nodes owns them, with `std::unique_ptr`, a container or a destructor, and helper nodes are local
  variables. `ListNode` and `TreeNode` are plain pointers, as on LeetCode; the helper frees them when the program ends.
  On Linux, `make sanitize` fails when memory leaks.
* The code follows modern C++ practice rather than another language: standard containers and algorithms, `std::midpoint` for the middle of
  two numbers, parameters by `const` reference, and no copies that are not needed.
* READMEs of projects with the hand-written hash table show how to use `std::unordered_map` in an interview instead.
* Tests cover the examples from the statement and edge cases. All variants of a problem pass the same tests.

### Complexity

* **Both time and space complexity are given for every variant**, with a short reason where it is not obvious.
* They appear in the README, in the Complexity tab with a growth chart, in the last step of the animation (also spoken), and in the index.
* When a problem has several variants, their costs are shown side by side.

### How to run

* **Every variant has a step-by-step guide on how to run it, in three formats with the same content**: `HOW_TO_RUN.md`, `HOW_TO_RUN.html` and
  `HOW_TO_RUN.pdf`.
* It uses the exact commands of that project and covers: the tools needed on macOS, Linux and Windows, opening the folder, building and running
  the tests with the output to expect, watching the animation, trying your own input, the sanitizers, CMake, cleaning up, and common problems.
* Steps that do not apply to a variant are left out, and special cases, such as slow tests, are mentioned.
* The main folder has the same guide, also in the three formats, for running one version, one problem or the whole collection.
* The READMEs link to the guides. The guides are generated, so they always match the project.

## 3. Animation

Every variant has `animation/index.html`, a single file that works offline.

The narration uses the voice "Amy" by default. She runs in the browser and comes from `https://jk-boot-up.github.io/voice/amy.js`, so she sounds the same on every computer; the list on the page also has the computer's own voices, which read when Amy cannot be loaded.
The voice picked in the player is remembered.

The walkthrough is driven by one player bar at the bottom, the same on all the websites (`https://jk-boot-up.github.io/player/player.js`): Back, Play, Next, a line to move along, and the sound. Voice, speed and colours are in its Settings. Offline, the page shows its own buttons.

* **Walkthrough:** the algorithm is animated step by step on real input, with play, pause, step and speed controls.
* **Audio narration:** each step is read aloud by the browser. A button (or the `N` key) turns the audio **on or off**, and the choice is remembered.
  With the audio off, the same text is still shown.
* **Themes:** Light, Medium and Dark, remembered between visits.
* **Scenarios** are named after what they show. They are never numbered: no "1st demo", "2nd demo" or "Example 2".

## 4. Index

* `index.html` (searchable) and `README.md` list every problem, approach and animation.
* In `index.html`, the problem titles and the version names open the animation player directly; separate "code" links open the project, and "how to run" links open the run guide of the version. All of them open in a new tab.
* The default order is the **best order for learning**: stages that build on each other, from arrays to advanced structures; easy to hard
  within a stage; most asked by companies first within a difficulty.
* `index.html` can also be sorted by number of companies or by LeetCode number.
* Both files are generated, so they always match the projects.

## 5. Generating and checking

| What | Where |
|------|-------|
| Problem definitions, one file per problem | `tools/problems/pNNNN.py` |
| Companies per problem | `tools/companies.json` |
| Learning stages | `STAGES` in `tools/generate.py` |
| Hash table, list and tree nodes, test framework | `tools/helpers/` |
| Animation player and themes | `tools/engine/` |
| Guides on how to run the projects | `tools/run_guide.py` |

```bash
python3 tools/generate.py                      # rebuild every project and both indexes
make test                                      # build and test every project
python3 tools/test_all.py --target sanitize    # the same with the sanitizers
node tools/check_animations.js                 # play every step of every animation (needs Playwright)
```

A problem is done when its tests pass, every step of its animations plays without errors, every variant states its time and space complexity, and its
`HOW_TO_RUN` guide exists in all three formats.

## 6. Git

* Commits and pushes carry no AI attribution.
