class Solution {
public:
    bool isIsomorphic(string s, string t) {
        if (static_cast<int>(s.size()) != static_cast<int>(t.size()))
            return false;
        unordered_map<int, int> mppS;
        unordered_map<int, int> mppT;

        for (int i = 0; i < static_cast<int>(s.size()); i++) { // TC: O(n)
            char a = s[i], b = t[i];

            if (mppS.count(a) && mppS[a] != b)
                return false;
            if (mppT.count(b) && mppT[b] != a)
                return false;

            mppS[a] = b; // TC: O(1) avg case worse O(n)
            mppT[b] = a; // TC: O(1) avg case worse O(n)
            // O(n) + O(n) = O(2n) = O(n) worst case
        }
        return true;
    }
};
// TC: O(n) avg and O(n^2) worst Case
// SC:O(1)