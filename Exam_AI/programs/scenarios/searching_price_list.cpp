// SCENARIO: searching a price list (linear search + binary search)
// The lab asks for a product lookup: linear search on an unsorted list and
// binary search on the sorted one.
#include <iostream>
using namespace std;

const int SIZE = 8;

int linearSearch(int prices[], int n, int price) {
    for (int i = 0; i < n; i++) if (prices[i] == price) return i;
    return -1;
}

int binarySearch(int prices[], int n, int price) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (prices[middle] == price) return middle;
        if (prices[middle] < price) low = middle + 1;
        else high = middle - 1;
    }
    return -1;
}

void sortPrices(int prices[], int n) {
    for (int i = 1; i < n; i++) {          // prices must be sorted for binary search
        int key = prices[i], j = i - 1;
        while (j >= 0 && prices[j] > key) { prices[j + 1] = prices[j]; j--; }
        prices[j + 1] = key;
    }
}

void display(int prices[], int n) {
    cout << "prices: ";
    for (int i = 0; i < n; i++) cout << prices[i] << " ";
    cout << endl;
}

int main() {
    int prices[SIZE] = {450, 120, 890, 300, 675, 210, 990, 540};
    display(prices, SIZE);

    cout << "linear search 675 : index " << linearSearch(prices, SIZE, 675) << endl;
    cout << "linear search 111 : index " << linearSearch(prices, SIZE, 111) << endl;

    sortPrices(prices, SIZE);
    cout << "sorted for binary : ";
    display(prices, SIZE);

    cout << "binary search 675 : index " << binarySearch(prices, SIZE, 675) << endl;
    cout << "binary search 990 : index " << binarySearch(prices, SIZE, 990) << endl;
    cout << "binary search 111 : index " << binarySearch(prices, SIZE, 111) << endl;

    system("pause");
    return 0;
}
