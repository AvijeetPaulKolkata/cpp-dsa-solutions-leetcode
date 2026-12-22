class Solution {
public:
    bool isPalindrome(int x) {
        if(x<0) return false;
        long long reverse_num = 0; //SC:O(1)
        int temp_num = x; //SC:O(1)
        while(x>0){ //TC: O(log base 10 x)
            reverse_num = (reverse_num * 10) + (x % 10);
            x = x /10;
        }
        if(temp_num == reverse_num){
            return true;
        }
        return false;
    }
};
//TC: O(log base 10 x)
//SC: SC:O(1)