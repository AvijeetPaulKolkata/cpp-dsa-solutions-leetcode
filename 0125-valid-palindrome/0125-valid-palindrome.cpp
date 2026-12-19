// TODO: Revisit with O(1) space two-pointer approach
class Solution {
public:
    bool isPalindrome(string s) {
        string lower_str;
        for (char& c : s) { //TC : O(n) , SC : O(n)
            if (isalnum(static_cast<unsigned char>(c))) {
                lower_str += tolower(static_cast<unsigned char>(c));
            }
        }
        int left = 0; 
        int right = static_cast<int>(lower_str.size())-1;
        string temp_str = lower_str;
        while(left < right){ 
            swap(lower_str[left], lower_str[right]);//TC : O(1) , SC : O(1)
            left++;
            right--;
        }
        if(lower_str == temp_str){
            return true;
        }
        return false;
    }
};
//Total TC : O(n) , Total SC : O(n)