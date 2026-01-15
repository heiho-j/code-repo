#include <bits/stdc++.h>
using namespace std;

struct Node {
    char val;
    Node *l, *r;
    Node(char v): val(v), l(nullptr), r(nullptr) {}
};

string pre, in;
int n;

/* 由先序 pre[pl..pr] 和中序 in[il..ir] 重建二叉树，返回根指针 */
Node* build(int pl, int pr, int il, int ir) {
    if (pl > pr) return nullptr;          // 空区间
    char rv = pre[pl];                    // 当前根字符
    int k;
    for (k = il; k <= ir; ++k)            // 线性扫描找根在中序的位置
        if (in[k] == rv) break;
    int leftCnt = k - il;                 // 左子树结点个数
    Node* node = new Node(rv);
    node->l = build(pl + 1, pl + leftCnt, il, k - 1);
    node->r = build(pl + leftCnt + 1, pr, k + 1, ir);
    return node;
}

/* 计算以 p 为根的树深度 */
int depth(Node* p) {
    if (!p) return 0;
    return 1 + max(depth(p->l), depth(p->r));
}

/* 计算以 p 为根的树叶子数 */
int leaves(Node* p) {
    if (!p) return 0;
    if (!p->l && !p->r) return 1;
    return leaves(p->l) + leaves(p->r);
}  

/* 后序释放内存（可选） */
void destroy(Node* p) {
    if (!p) return;
    destroy(p->l);
    destroy(p->r);
    delete p;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> pre >> in;
    n = pre.size();
    Node* root = build(0, n - 1, 0, n - 1);
    cout << depth(root) << '\n' << leaves(root) << '\n';
    destroy(root);   // 防内存泄漏
    return 0;
}
