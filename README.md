###  LeetCode C++ DSA Practice

![C++](https://img.shields.io/badge/Language-C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![LeetCode](https://img.shields.io/badge/Platform-LeetCode-FFA116?style=flat-square&logo=leetcode&logoColor=white)
![Status](https://img.shields.io/badge/Focus-Clean%20Code%20%26%20TC%2FSC-8A2BE2?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-success?style=flat-square&labelColor=0d1117)
![Automation](https://img.shields.io/badge/Synced%20via-LeetHub%20%2B%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white&labelColor=0d1117)
[![LeetCode Profile](https://img.shields.io/badge/LeetCode-Avijeet%20Paul-FFA116?style=flat-square&logo=leetcode&logoColor=white&labelColor=0d1117)](https://leetcode.com/u/avijeet_paul/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Avijeet%20Paul-0A66C2?style=flat-square&logo=linkedin&logoColor=white&labelColor=0d1117)](https://www.linkedin.com/in/avijeet-paul-554784392/)
[![Gmail](https://img.shields.io/badge/Gmail-avijeetpaul100%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white&labelColor=0d1117)](mailto:avijeetpaul100@gmail.com)
[![iCloud Mail](https://img.shields.io/badge/iCloud-avijeetpaul%40icloud.com-3693F3?style=flat-square&logo=apple&logoColor=white&labelColor=0d1117)](mailto:avijeetpaul@icloud.com)

###  Curated C++ DSA solutions emphasizing clean code, edge-case handling, and optimal time/space complexity.

- **Focus Areas:**
  - **Core Data Structures:** Arrays · Strings · Hashing · Linked Lists · Stacks & Queues · Trees & BST · Heaps / Priority Queues · Tries · Graphs · Disjoint Set (Union-Find)
  - **Algorithms & Patterns:** Two Pointers · Sliding Window · Binary Search · Sorting · Prefix Sum · Recursion & Backtracking · Greedy · Dynamic Programming · Bit Manipulation · Divide & Conquer
- **Workflow:** Local C++ practice → Warning-free `Solution` class (explicit TC/SC) → LeetCode & GitHub sync


## How It Works (Automated Tracking)

This repository stays up to date automatically using a lightweight CI/CD pipeline:

1. **Sync via LeetHub 3.0:** When a C++ solution is accepted on LeetCode, LeetHub 3.0 pushes the code and metadata directly to this repository.
2. **GitHub Actions Worker (`.github/workflows/`):** Every new push triggers an automated workflow on an Ubuntu runner that checks out the repository and sets up Python.
3. **Python Tracker (`scripts/update_tracker.py`):** The script scans all problem folders (skipping non-problem directories), extracts time/space complexity annotations and `TODO` revisit notes, and organizes solved problems by topic.
4. **Auto-Commit:** If any entries change, `github-actions[bot]` commits the updated index back to `main`, keeping this `README.md` synced without manual edits.


> **Local Setup:** Solutions are written, dry-run, and tested locally in C++ (VS Code) before submission.

---

<!---LeetCode Topics Start-->
### Progress by Topic

### Two Pointers

| Problem | Difficulty | Notes |
| :--- | :---: | :--- |
| [0344-reverse-string](https://github.com/AvijeetPaulKolkata/LeetCode--CPP-DSA-Practice/tree/main/0344-reverse-string/) | 🟢 Easy | In-place swap · `O(n)` time, `O(1)` space · TC: `O(n)` · SC: `O(1)` |
| [0125-valid-palindrome](https://github.com/AvijeetPaulKolkata/LeetCode--CPP-DSA-Practice/tree/main/0125-valid-palindrome/) | 🟢 Easy | Filter + reverse compare · `O(n)` time, `O(n)` space *(revisit with two-pointer; TODO: `O(1)` space)* · TC: `O(n) , SC : O(n)` · SC: `two-pointer approach` *(revisit; TODO: Revisit with O(1)* |

### String

| Problem | Difficulty | Notes |
| :--- | :---: | :--- |
| [0344-reverse-string](https://github.com/AvijeetPaulKolkata/LeetCode--CPP-DSA-Practice/tree/main/0344-reverse-string/) | 🟢 Easy | In-place swap · `O(n)` time, `O(1)` space · TC: `O(n)` · SC: `O(1)` |
| [0125-valid-palindrome](https://github.com/AvijeetPaulKolkata/LeetCode--CPP-DSA-Practice/tree/main/0125-valid-palindrome/) | 🟢 Easy | Filter + reverse compare · `O(n)` time, `O(n)` space *(revisit with two-pointer; TODO: `O(1)` space)* · TC: `O(n) , SC : O(n)` · SC: `two-pointer approach` *(revisit; TODO: Revisit with O(1)* |
| [0242-valid-anagram](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0242-valid-anagram/) | 🟢 Easy | TC: `O(n)` · SC: `O(26) -> O(1)` |
| [0796-rotate-string](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0796-rotate-string/) | 🟢 Easy | TC: `O(n (for s) x n(for Goal) ) = O(n^2)` · SC: `O (n(for s) + n(for another s) ) = O(2n) = O(n) & TC: O(n (for s) x n(for Goal) ) = O(n^2)` |
| [0205-isomorphic-strings](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0205-isomorphic-strings/) | 🟢 Easy | TC: `O(n)` avg and `O(n^2)` worst Case · SC: `O(1)` |
| [0451-sort-characters-by-frequency](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0451-sort-characters-by-frequency/) | 🟡 Medium | TC: `O(n)` · SC: `O(1)` |
| [3545-minimum-deletions-for-at-most-k-distinct-characters](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/3545-minimum-deletions-for-at-most-k-distinct-characters/) | 🟢 Easy | TC: `O(n)` · SC : `O(1) [O(k) where k <= 26 distinct chars.]` |
| [0014-longest-common-prefix](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0014-longest-common-prefix/) | 🟢 Easy | TC: `O(NlogN x L), L = strs[i].length , Sc: O(logN)` · SC: `O(logN)` *(revisit; TODO: Revisit with more optimization)* |
| [0009-palindrome-number](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0009-palindrome-number/) | 🟢 Easy | TC: `O(log base 10 x)` · SC: `O(1)` |

### Hash Table

| Problem | Difficulty | Notes |
| :--- | :---: | :--- |
| [0242-valid-anagram](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0242-valid-anagram/) | 🟢 Easy | TC: `O(n)` · SC: `O(26) -> O(1)` |
| [0001-two-sum](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0001-two-sum/) | 🟢 Easy | TC: `O(n)` · SC: `O(n)` |
| [0205-isomorphic-strings](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0205-isomorphic-strings/) | 🟢 Easy | TC: `O(n)` avg and `O(n^2)` worst Case · SC: `O(1)` |
| [0451-sort-characters-by-frequency](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0451-sort-characters-by-frequency/) | 🟡 Medium | TC: `O(n)` · SC: `O(1)` |
| [3545-minimum-deletions-for-at-most-k-distinct-characters](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/3545-minimum-deletions-for-at-most-k-distinct-characters/) | 🟢 Easy | TC: `O(n)` · SC : `O(1) [O(k) where k <= 26 distinct chars.]` |

### General

| Problem | Difficulty | Notes |
| :--- | :---: | :--- |
| [0172-factorial-trailing-zeroes](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0172-factorial-trailing-zeroes/) | 🟡 Medium | TC: `O(log base 5 n)` · SC: `O(1)` |
| [0509-fibonacci-number](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0509-fibonacci-number/) | 🟢 Easy | TC: `O(2^N + 1)` --> `O(2^N)`, SC: `O(N)` (recursion stack depth) *(revisit; TODO: Revisit Optimize -> TC: `O(N)`, SC: `O(1)`* *(revisit; TODO: Revisit Optimize -> TC: O(N)* |

### Array

| Problem | Difficulty | Notes |
| :--- | :---: | :--- |
| [0001-two-sum](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0001-two-sum/) | 🟢 Easy | TC: `O(n)` · SC: `O(n)` |
| [0014-longest-common-prefix](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0014-longest-common-prefix/) | 🟢 Easy | TC: `O(NlogN x L), L = strs[i].length , Sc: O(logN)` · SC: `O(logN)` *(revisit; TODO: Revisit with more optimization)* |
| [0344-reverse-string](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/0344-reverse-string/) | 🟢 Easy | In-place swap · `O(n)` time, `O(1)` space · TC: `O(n)` · SC: `O(1)` |
| [1752-check-if-array-is-sorted-and-rotated](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/1752-check-if-array-is-sorted-and-rotated/) | 🟢 Easy | TC: `O(N^2)` · SC: `O(N)` *(revisit; TODO : Revisit O(N)* ----> *(Revisited TC: O(N) · SC: `O(1)` * |
| [2104-sum-of-subarray-ranges](https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main/2104-sum-of-subarray-ranges/) | 🟡 Medium | TC: `O(n)` · SC: `O(1)` *(revisit; TODO Revisit after learning stack need to make it TC O(n)* |
<!---LeetCode Topics End-->
