class Solution {
public:
    int trailingZeroes(int n) {
        int count = 0;
        while(n>0){ //TC: O(log base 5 n)
            n/=5;
            count+=n;
        }
        return count;
    }
};
//TC: O(log base 5 n) , SC: O(1)