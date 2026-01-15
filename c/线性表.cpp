#include <stdio.h>
#include <stdlib.h>

#define LIST_SIZE 100
#define LISTINCREMENT 10

typedef struct {
    int age;
    char name[20];
    bool gender;
} Elemtype;

typedef struct {
    Elemtype *elem;
    int length;
    int listsize;
} SqList;

bool Initlist(SqList &L)
{
    L.elem=(Elemtype *)malloc(LIST_SIZE * sizeof(Elemtype));
    if(!L.elem) 
    exit(0);
    L.length=0;
    L.listsize=LIST_SIZE;
    return true;
}

bool DestoryList(SqList &L)
{
    if(L.elem)
    {
        free(L.elem);
        L.elem=NULL;
    }
    L.length=0;
    L.listsize=0;
    return true;
}

bool ListEmpty(SqList L)
{
    if(L.length==0)
    return true;
    else
    return false;
}

int ListLength(SqList L)
{
    return L.length;
}

bool PeiorElem(SqList L,Elemtype e,Elemtype &pre_e)
{
    
    for (int i=1;i<L.length;i++) //从第二个数组元素开始
    {
        if(L.elem[i].age == e.age)
        {
            pre_e=L.elem[i-1];
            return true;
        }
    }
    return false;
}

bool ListInsert(SqList &L,int i,Elemtype e)
{
    //判定i的合法性以及存储空间
    if(i<1 || i>L.length+1)
    return false;
    if(L.length>=L.listsize)
    {
        Elemtype *newbase=(Elemtype *)realloc(L.elem,(L.listsize+LISTINCREMENT)*sizeof(Elemtype));
        if(!newbase)
        exit(0);
        L.elem=newbase;
        L.listsize+=LISTINCREMENT;
    }  
    //插入
    // Elemtype *q = L.elem[i-1];
    // for(Elemtype *p=L.elem[L.length-1];p>=q;--p)
    //     *(p+1)=*p;
    // *q =e;
    // L.length++;
    // return true;

    for (int j=L.length;j>=i;j--)
        L.elem[j]=L.elem[j-1];
    L.elem[i-1]=e;
    L.length++;
    return true;
}

bool ListDelete(SqList &L,int i,Elemtype &e)
{
    if(i<1 || i>L.length)
    return false;
    e=L.elem[i-1];
    for(int j=i;j<L.length;j++)
        L.elem[j-1]=L.elem[j];
    L.length--;
    return true;
}

//单链表
typedef struct LNode{
    Elemtype data;
    LNode* next;
}LNode,* LinkList;

LinkList L=(LNode*)malloc(sizeof(LNode));
LNode* p;

bool InitList(LinkList &L)
{
    L=(LNode*)malloc(sizeof(LNode));
    L->next=NULL;
    return true;
}

bool GetElem(LinkList L,int i,Elemtype &e)
{
    p=L->next;
    int j=1;
    while(p&&j<i)
    {
        p=p->next;
        ++j;
    }
    if (!p || j>i)
        return false;
    e=p->data;
    return true;
}


bool InitList(LinkList &L)
{
    L=NULL;
    return true;
}

bool ListInsert(LinkList &L,int i,Elemtype e)
{
    p=L;
    int j=1;
    while(p&&j<i-1)
    {
        p=p->next;
        ++j;
    }
    if (!p || j>i-1)
        return false;
    LNode* s=(LNode*)malloc(sizeof(LNode));
    s->data=e;
    s->next=p->next;
    p->next=s;
    return true;
}

