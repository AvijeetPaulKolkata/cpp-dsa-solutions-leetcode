class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        int n = nums.size();
        long long sum = 0;
        for (int j = 0; j < n; j++) { //TC:O(n)
            int smallest = nums[j];
             int largest = nums[j];

            for (int k = j; k < n; k++) { //TC:O(n^2)
                smallest = min(smallest, nums[k]);
                largest = max(largest, nums[k]);
                sum += (long long)(largest - smallest);
            }
        }
        return sum;
    }
};
// Tc : O(n^2) , SC: O(1)
// TODO Revisit after learning stack need to make it TC O(n).
