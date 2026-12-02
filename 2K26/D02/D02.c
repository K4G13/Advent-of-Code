#include <stdio.h>

#define RESET "\033[0m"
#define YELLOW "\033[93m"
#define GRAY "\033[37m"
#define RED "\033[91m"

int dist(int s, int e){
    const char order[] = "roygbv";
    int idx_s,idx_e;
    for(int i=0;i<6;i++){
        if((int)order[i]==s) idx_s = i;
        if((int)order[i]==e) idx_e = i;
    }
    if(idx_e>idx_s) return idx_e - idx_s;
    return 6 - idx_s + idx_e;
}

void silver_star(FILE *fptr){
    int total_dist = 0;
    int prev = 'r';
    int curr;
    rewind(fptr);
    while( (curr=fgetc(fptr)) != EOF ){
        total_dist += dist(prev,curr);
        prev = curr;
    }
    printf(GRAY"* %d\n"RESET,total_dist);
}

int next_opt(int curr, int *available){
    int key;
    int value = 0;
    for(int i=0;i<256;i++){
        if(!available[i]) continue;
        int d = dist(curr,i);
        if(d>value){
            key = i;
            value = d;
        }
    }
    return key;
}

void gold_star(FILE *fptr){

    int counts[256] = {0}; // amount of each waypoint in program 
    int available[256] = {0}; // unique waypoints (1 exist, 0 doesnt)
    int available_count = 0;
    int buff;
    rewind(fptr);
    while( (buff=fgetc(fptr)) != EOF ){ 
        counts[buff]+=1;
        available[buff]=1;
     }
    for(int i=0;i<256;i++) available_count+= available[i];
    
    int curr = 'r';
    int total_dist = 0;
    while(available_count--){
        int next = next_opt(curr,available);
        available[next] = 0;
        total_dist += dist(curr,next) + 6*(counts[next]-1);
        curr = next;
    }

    printf(YELLOW"* %d\n"RESET,total_dist);
}

int main(int argc, char *argv[]){
    FILE *fptr = fopen(argv[1], "r");
    if(fptr==NULL){printf(RED"wrong fill or missing"RESET);return 1;}

    silver_star(fptr);
    gold_star(fptr);

    fclose(fptr);
    return 0;
}