#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

#define MAXV 10005

typedef struct ArcNode {
    int adjvex;
    struct ArcNode *nextarc;
} ArcNode;

typedef struct {
    int data;
    ArcNode *firstarc;
} VNode;

typedef struct {
    VNode vertices[MAXV];
    int vexnum, arcnum;
} ALGraph;

bool visited[MAXV];
int level[MAXV];
int queue[MAXV], front, rear;

void InitQueue(void) { front = rear = 0; }
bool QueueEmpty(void) { return front == rear; }
void EnQueue(int v) { queue[rear++] = v; }
int DeQueue(void) { return queue[front++]; }

void buildG(ALGraph *G) {
    scanf("%d %d", &G->vexnum, &G->arcnum);
    for (int i = 0; i < G->vexnum; ++i) {
        G->vertices[i].data = i + 1;
        G->vertices[i].firstarc = NULL;
    }
    for (int i = 0; i < G->arcnum; ++i) {
        int a, b;
        scanf("%d %d", &a, &b);
        --a; --b;
        /* 头插 a→b */
        ArcNode *p = (ArcNode *)malloc(sizeof(ArcNode));
        p->adjvex = b;
        p->nextarc = G->vertices[a].firstarc;
        G->vertices[a].firstarc = p;
        /* 头插 b→a */
        p = (ArcNode *)malloc(sizeof(ArcNode));
        p->adjvex = a;
        p->nextarc = G->vertices[b].firstarc;
        G->vertices[b].firstarc = p;
    }
}

int bfs6(ALGraph *G, int s) {
    int n = G->vexnum;
    for (int i = 0; i < n; ++i) visited[i] = false, level[i] = -1;
    InitQueue();
    visited[s] = true;
    level[s] = 0;
    int cnt = 1;
    EnQueue(s);

    while (!QueueEmpty()) {
        int u = DeQueue();
        if (level[u] == 6) continue;
        for (ArcNode *p = G->vertices[u].firstarc; p; p = p->nextarc) {
            int w = p->adjvex;
            if (!visited[w]) {
                visited[w] = true;
                level[w] = level[u] + 1;
                ++cnt;
                EnQueue(w);
            }
        }
    }
    return cnt;
}

/* ---------- 主程序 ---------- */
int main(void) {
    ALGraph G;
    buildG(&G);
    for (int s = 0; s < G.vexnum; ++s) {
        int num = bfs6(&G, s);
        printf("%d: %.2f%%\n", s + 1, 100.0 * num / G.vexnum);
    }
    return 0;
}
