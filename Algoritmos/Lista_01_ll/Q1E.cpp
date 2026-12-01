#include <iostream>

class ll_int {
private:
    struct ll_int_node {
        int value;
        struct ll_int_node* next;
    };

    ll_int_node* first;
    ll_int_node* last;

public:
    ll_int() {
        this->first = nullptr;
        this->last = nullptr;
    }

    void push_front(int value) {
        ll_int_node* new_node = new ll_int_node;
        new_node->value = value;
        new_node->next = this->first;

        if (this->first == nullptr)
            this->last = new_node;

        this->first = new_node;
    }

    void push_back(int value) {
        ll_int_node* new_node = new ll_int_node;
        new_node->value = value;
        new_node->next = nullptr;

        if (this->first == nullptr)
            this->first = new_node;
        else
            this->last->next = new_node;

        this->last = new_node;
    }

    void pop_front() {
        if (this->first == 0)
            return;

        ll_int_node* to_remove = this->first;

        if (this->last == this->first)
            this->last = 0;

        this->first = this->first->next;
        delete to_remove;
    }

    void pop_back() {
        if (this->last == nullptr)
            return;

        if (this->first == this->last) {
            delete this->first;
            this->first = nullptr;
            this->last = nullptr;
            return;
        }

        ll_int_node* current = this->first;

        while (current->next != this->last)
            current = current->next;

        current->next = nullptr;
        delete this->last;
        this->last = current;
    }

    int front() {
        if (this->first != nullptr)
            return this->first->value;
        else
            return -1;
    }

    int back() {
        if (this->last != nullptr)
            return this->last->value;
        else
            return -1;
    }

    int sum() {
        int ans = 0;
        ll_int_node* current = this->first;

        while (current != 0) {
            ans += current->value;
            current = current->next;
        }

        return ans;
    }
    
    int size(){
        int cont = 0;
        ll_int_node* current = this->first;
        
        while (current != nullptr) {
            cont += 1;
            current = current->next;
        }
        
        return cont;
    }
    
    int get_at(int i){
        ll_int_node* current = this->first;
        
        for (int c = 0; c < i; c++) {
            current = current->next;
        }
        
        return current->value;
    }
};

int main() {
    ll_int lista;

    lista.push_back(10);
    lista.push_back(20);
    lista.push_back(30);

    std::cout << lista.size() << std::endl;
    std::cout << lista.sum() << std::endl;
    std::cout << lista.get_at(2) << std::endl;
    return 0;
}

/*
A) O(n)
B) O(n)
*/