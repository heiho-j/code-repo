#include <cstdio>
#include <cstdlib>
using namespace std;

typedef struct Node {
    int coef;   // 系数
    int exp;    // 指数
    struct Node *next;
} Node, *pNode;

pNode head;

void build() {
    head = (pNode)malloc(sizeof(Node));
    head->next = NULL;
    pNode pre=head;
    int c, e;
    while (scanf("%d %d", &c, &e) == 2) 
    {
        pNode s=(pNode)malloc(sizeof(Node));
        s->coef=c;
        s->exp=e;
        s->next=NULL;
        pre->next=s;
        pre=s;
        if (getchar() == '\n') break;
    }
}

void derive() {
    int flag = 0;
    /* 先统计要输出的项数 */
    for (pNode p = head->next; p; p = p->next)
        if (p->exp != 0) ++flag;

    if (flag == 0) {              // 导数为零多项式
        printf("0 0\n");
        return;
    }

    /* 再次扫描，输出并控制空格 */
    for (pNode p = head->next; p; p = p->next) {
        if (p->exp == 0) continue;
        printf("%d %d", p->coef * p->exp, p->exp - 1);
        if (--flag) printf(" ");
    }
    printf("\n");
}

int main() {
    build();
    derive();
    return 0;
}