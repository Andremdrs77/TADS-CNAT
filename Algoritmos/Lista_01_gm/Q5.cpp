#include <iostream>
#include <vector>

std::vector<int> lista1 = {1, 2, 3, 4, 5};
std::vector<int> lista2 = {3, 4, 5, 6, 7};

unsigned int contar_comuns(const std::vector<int> &other) {
    unsigned int comuns = 0;

    for (int i = 0; i < lista1.size(); i++) {
        bool repetido = false;

        for (int k = 0; k < i; k++) {
            if (lista1[i] == lista1[k]) {
                repetido = true;
                break;
            }
        }

        if (repetido) {
            continue;
        }

        for (int j = 0; j < other.size(); j++) {
            if (lista1[i] == other[j]) {
                comuns++;
                break;
            }
        }
    }

    return comuns;
}

int main() {
    std::cout << contar_comuns(lista2);
    return 0;
}