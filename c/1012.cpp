#include <bits/stdc++.h>
#include <vector>
#include <iostream>
using namespace std;
 
struct Node{
    long long v,u;
};


int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n;
        cin >> n;
        vector<long long> a(n),b(n);
        for (int i = 0; i < n; i++)
        {
            cin >> a[i];
        }
        for (int i = 0; i < n; i++)
        {
            cin >> b[i];
        }
        vector<Node> nodes(n);
        for (int i = 0; i < n; i++) {
            nodes[i].v = a[i]+b[i];
            nodes[i].u = a[i]-b[i];
        }
        bool flag = false;
        vector<Node> nodes_u=nodes;
        vector<Node> nodes_v=nodes;


    return 0;
}
