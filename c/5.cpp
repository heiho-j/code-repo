#include <bits/stdc++.h>
using namespace std;

using ll = long long;
struct Record {
    string id;
    string name;
    int  score;
};

/* ----------  比较器  ---------- */
bool byId(const Record &a, const Record &b)   { return a.id < b.id; }
bool byName(const Record &a, const Record &b) {
    return a.name == b.name ? a.id < b.id : a.name < b.name;
}
bool byScore(const Record &a, const Record &b) {
    return a.score == b.score ? a.id < b.id : a.score < b.score;
}

/* ----------  手写快速排序  ---------- */
using Cmp = bool(const Record &, const Record &);
void quickSort(Record arr[], int left, int right, Cmp cmp) {
    if (left >= right) return;
    int i = left, j = right;
    Record pivot = arr[left + (right - left) / 2];   // 中间元素作为基准
    while (i <= j) {
        while (cmp(arr[i], pivot)) ++i;              // 左侧找到 ≥ pivot 的
        while (cmp(pivot, arr[j])) --j;              // 右侧找到 ≤ pivot 的
        if (i <= j) swap(arr[i++], arr[j--]);
    }
    quickSort(arr, left, j, cmp);
    quickSort(arr, i, right, cmp);
}


signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);

    int n, c;
    cin >> n >> c;
    vector<Record> a(n + 1);
    for (int i = 1; i <= n; ++i)
        cin >> a[i].id >> a[i].name >> a[i].score;

    /* 根据 c 选用不同比较器进行快速排序 */
    switch (c) {
        case 1: quickSort(a.data(), 1, n, byId);   break;
        case 2: quickSort(a.data(), 1, n, byName); break;
        case 3: quickSort(a.data(), 1, n, byScore);break;
    }

    for (int i = 1; i <= n; ++i)
        cout << a[i].id << ' ' << a[i].name << ' ' << a[i].score << '\n';

    return 0;
}
