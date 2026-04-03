////////////////////////////////////////////////////////////////
// Sort a linked list of 0s, 1s and 2s
////////////////////////////////////////////////////////////////
// Given the head of a linked list where nodes can contain 
// values 0s, 1s, and 2s only. Your task is to rearrange the 
// list so that all 0s appear at the beginning, followed by all
// 1s, and all 2s are placed at the end.
// Examples:
// Input: head = 1 → 2 → 2 → 1 → 2 → 0 → 2 → 2
// Output: 0 → 1 → 1 → 2 → 2 → 2 → 2 → 2
////////////////////////////////////////////////////////////////
// Explanation: All the 0s are segregated to the left end of the
// linked list, 2s to the right end of the list, and 1s in
// between. The final list will be:
////////////////////////////////////////////////////////////////
// Input: head = 2 → 2 → 0 → 1
// Output: 0 → 1 → 2 → 2
// Explanation: After arranging all the 0s, 1s and 2s in the
// given format, the output will be:
////////////////////////////////////////////////////////////////
// Constraints:
// 1 ≤ no. of nodes ≤ 10^6
// 0 ≤ node->data ≤ 2
////////////////////////////////////////////////////////////////
# include <iostream>
////////////////////////////////////////////////////////////////
using namespace std;
////////////////////////////////////////////////////////////////
struct Node {
    int   data;
    Node* next = nullptr;
    Node( int data ): data( data ) {}
};
ostream& operator<<( ostream& s, const Node* p ){
    while( p ) {
        s << p->data << "->";
        p = p->next;
    }
    return s << "NULL";
}
////////////////////////////////////////////////////////////////
inline Node* detach( Node* p ){
    Node* n = p->next;
    p->next = n->next;
    return n;
}
////////////////////////////////////////////////////////////////
inline void attach( Node*p, Node* ahead ){
    p->next = ahead->next;
    ahead->next = p;
}
////////////////////////////////////////////////////////////////
struct Solution {
Node* segregate( Node* list ){
    Node* ahead = new Node{ 4 };
    ahead->next = list;
    Node* p = ahead;
    while( p->next and p->next->data == 0 ){
        p = p->next;
    }
    if( p->next == nullptr ){ return ahead->next; } // all nil
    Node* phony = new Node( 3 );
    attach( phony, p );
    p = (phony->next->data == 1) ? phony->next : phony;
    while( p->next ){
        switch( p->next->data ){
        case 0: attach( detach( p ), ahead ); break;
        case 1: attach( detach( p ), phony ); break;
        default: p = p->next;
        }
    }
    phony->data = 0;
    return ahead->next->next;
}};

                         ///////    ////  //
int main() {            ///////    ////  //
    int data;          ///////    ////  //
    Node ahead{ 0 };  ///////    ////  //
    Node* prev = &ahead;////    ////  //
    while( cin >> data ){//    ////  //                        /
        Node* curr = new Node( data );                        //
        prev->next = curr;   ////  //                        ///
        prev = curr;////    ////  //                        ////
    }          ////////    ////  //                        /////
    cout << Solution().segregate( ahead.next );           //////
}            ////////    ////  //                        ///////
            ////////    ////  //                        ////////

////////////////////////////////////////////////////////////////
// Test Cases Passed:                                1111 / 1111
// Points Scored:                                          4 / 4
// Your Total Score:                                        1966 
// Time Taken:                                              0.11
