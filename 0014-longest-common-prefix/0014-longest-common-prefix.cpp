class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        sort(strs.begin(), strs.end()); //TC: O(NlogN x L), L = strs[i].length , Sc: O(logN)
        const string& a = strs.front();//TC: O(1), SC: O(1)
        const string& b = strs.back();//TC: O(1), SC: O(1)
        size_t i = 0;
        while(i<a.size() && i<b.size() && a[i] == b[i]){ //TC: O(L), SC: O(1)
            i++;
        }
        return a.substr(0,i); 
    }
};
//TC: O(NlogN x L) 
//SC: O(logN)
// TODO: Revisit with more optimization..