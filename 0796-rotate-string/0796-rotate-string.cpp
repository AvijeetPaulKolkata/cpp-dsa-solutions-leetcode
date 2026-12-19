class Solution {
public:
    bool rotateString(string s, string goal) {
        if(static_cast<int>(s.size()) != static_cast<int>(goal.size())) return false;
        if((s+s).find(goal) == string::npos) return false; //SC : O (n(for s) + n(for another s) ) = O(2n) = O(n) & TC: O(n (for s) x n(for Goal) ) = O(n^2)
        return true;
    }
};
// TC: O(n^2) SC: O(n)