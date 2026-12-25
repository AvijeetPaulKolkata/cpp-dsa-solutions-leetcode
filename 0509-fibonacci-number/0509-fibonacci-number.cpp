class Solution {
public:
    int fib(int n) {
        if(n == 0 || n == 1) return n; //TC : O(1)
        return fib(n-1)+fib(n-2); // TC: O(2^N) --> 2 fib call per N, SC: O(N)
    }
};
// TC: O(2^N + 1) --> O(2^N), SC: O(N) (recursion stack depth)
// TODO: Revisit Optimize -> TC: O(N), SC: O(1)