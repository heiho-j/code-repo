#include <bits/stdc++.h>
using namespace std;

struct Node
{
    char data;
    struct Node *l, *r;
    Node(char v) {
    data= v;
    l = nullptr;
    r = nullptr;
}
};


string pre,in;
int n;

Node* build (int pl, int pr,int il, int ir)
{
    if (pl > pr) return nullptr;
    char p=pre[pl];
    int k;
    for(k=il;k<=ir;k++)
        if(in[k]==p) break;
    int L=k-il;
    Node* node=new Node(p);
    node->l=build(pl+1,pl+L,il,k-1);
    node->r=build(pl+L+1,pr,k+1,ir);
    return node;
}

int depth(Node* root)
{
    if(!root) return 0;
    return 1+max(depth(root->l),depth(root->r));
}

int leaves (Node* root)
{
    if(!root) return 0;
    if(!root->l && !root->r) return 1;
    return leaves(root->l)+leaves(root->r);
}

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> pre >> in;
    n = pre.size();
    Node* root = build(0, n - 1, 0, n - 1);
    cout << depth(root) << '\n' << leaves(root) << '\n';
    return 0;
}
