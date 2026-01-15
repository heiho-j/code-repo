
#include <cstdio>
#include <cstdlib>
using namespace std;

typedef struct Node {
    int coef;   // 系数
    int exp;    // 指数
    struct Node *next;
} Node, *pNode;

pNode head;

/* 按指数降序插入，保证链表始终有序 */
void insert(int c, int e) {
    if (c == 0) return;          // 零系数直接忽略
    pNode pre = head, p = head->next;
    while (p && p->exp > e) {    // 找到第一个指数 ≤ e 的位置
        pre = p;
        p = p->next;
    }
    if (p && p->exp == e) {      // 指数相同则合并
        p->coef += c;
        if (p->coef == 0) {      // 合并后系数为 0，则删除该节点
            pre->next = p->next;
            free(p);
        }
        return;
    }
    /* 新建节点并插入到 pre 之后 */
    pNode s = (pNode)malloc(sizeof(Node));
    s->coef = c;
    s->exp  = e;
    s->next = p;
    pre->next = s;
}

/* 读入一行，按降序建立多项式链表 */
void build() {
    head = (pNode)malloc(sizeof(Node));
    head->next = NULL;
    int c, e;
    while (scanf("%d %d", &c, &e) == 2) {
        insert(c, e);
        if (getchar() == '\n') break;
    }
}

/* 求导并输出，末尾无多余空格 */
void derive() {
    int cnt = 0;
    /* 先统计要输出的项数 */
    for (pNode p = head->next; p; p = p->next)
        if (p->exp != 0) ++cnt;

    if (cnt == 0) {              // 导数为零多项式
        printf("0 0\n");
        return;
    }

    /* 再次扫描，输出并控制空格 */
    for (pNode p = head->next; p; p = p->next) {
        if (p->exp == 0) continue;
        printf("%d %d", p->coef * p->exp, p->exp - 1);
        if (--cnt) printf(" ");
    }
    printf("\n");
}

/* 释放整条链表 */
void destroy() {
    pNode p = head;
    while (p) {
        pNode t = p;
        p = p->next;
        free(t);
    }
}

int main() {
    while (true) {
        build();
        derive();
        destroy();
        if (feof(stdin)) break;   // 读到 EOF 结束
    }
    return 0;
}
