#include <bits/stdc++.h>
using namespace std;

using ll  = long long;
const int MAXP = 1000;      
int htab[MAXP];             

/* 初始化哈希表：全部置为 -1 表示空 */
void htab_init(int p) {
    fill(htab, htab + p, -1);
}

/* 插入 key，返回最终存放位置 */
int htab_insert(int key, int p) {
    int pos = key % p;
    while (htab[pos] != -1 && htab[pos] != key)
        pos = (pos + 1) % p;
    if (htab[pos] == -1) htab[pos] = key;
    return pos;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);

    int n, p;
    cin >> n >> p;

    htab_init(p);

    for (int i = 0; i < n; ++i) {
        int x; cin >> x;
        int pos = htab_insert(x, p);
        cout << pos << (i + 1 < n ? ' ' : '\n');
    }

    return 0;
}
