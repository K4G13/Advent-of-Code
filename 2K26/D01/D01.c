#include <stdio.h>
#include <stdlib.h>

#define RESET "\033[0m"
#define YELLOW "\033[93m"
#define GRAY "\033[37m"
#define RED "\033[91m"

typedef struct {
    int id, count;
} Entry;

int compare(const void *a, const void *b){
    return ((Entry*)b)->count - ((Entry*)a)->count;
}

int main(int argc, char **argv){
    
    FILE *file = fopen(argv[1], "r");
    if(file==NULL){
        printf(RED"Wrong or missing file"RESET);
        return 1; }
    Entry *dict = NULL;
    int size = 0, num;

    while(fscanf(file,"%d",&num) == 1){
        int idx;
        for(idx=0; idx<size && dict[idx].id != num; idx++);
        if(idx<size) dict[idx].count++;
        else{
            dict = realloc(dict,(size+1)*sizeof(Entry));
            dict[size++] = (Entry){num,1}; }
    }
    
    qsort(dict,size,sizeof(Entry),compare);

    int silver=1,gold=1;
    for(int i=0;i<3;i++)silver*=dict[i].id;
    for(int i=size-1;i>=size-3;i--)gold*=dict[i].id;

    printf(GRAY"* %d\n"RESET,silver);
    printf(YELLOW"* %d"RESET,gold);
}