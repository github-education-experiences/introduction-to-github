// SCENARIO: searching a shop's price list
// The lab asks for a product lookup: linear search on an unsorted list and
// binary search on the sorted one.
#include <iostream>
using namespace std;

const int CAPACITY = 20;

class PriceLookup {
private:
    int prices[CAPACITY];
    int count;

public:
    PriceLookup() { count = 0; }

    bool isEmpty() const { return count == 0; }
    bool isFull()  const { return count >= CAPACITY; }

    void load(int values[], int total) {
        count = 0;
        for (int i = 0; i < total; i++) {
            if (isFull()) { cout << "Price list is full, " << values[i] << " rejected" << endl; break; }
            prices[count++] = values[i];
        }
    }

    void sortPrices() {                 // binary search needs sorted prices
        for (int i = 1; i < count; i++) {
            int key = prices[i], j = i - 1;
            while (j >= 0 && prices[j] > key) { prices[j + 1] = prices[j]; j--; }
            prices[j + 1] = key;
        }
    }

    int linearSearch(int price) const {
        for (int i = 0; i < count; i++) if (prices[i] == price) return i;
        return -1;
    }

    int binarySearch(int price) const {
        int low = 0, high = count - 1;
        while (low <= high) {
            int middle = low + (high - low) / 2;
            if (prices[middle] == price) return middle;
            if (prices[middle] < price) low = middle + 1;
            else high = middle - 1;
        }
        return -1;
    }

    void report(const char* label, int price, int index) const {
        if (index == -1) cout << label << price << " : not found in the price list" << endl;
        else cout << label << price << " : shelf position " << index << endl;
    }

    void display() const {
        cout << "prices: ";
        if (isEmpty()) { cout << "(empty)" << endl; return; }
        for (int i = 0; i < count; i++) cout << prices[i] << " ";
        cout << endl;
    }
};

int main() {
    int prices[8] = {450, 120, 890, 300, 675, 210, 990, 540};
    PriceLookup shop;

    shop.load(prices, 8);
    shop.display();
    shop.report("linear ", 675, shop.linearSearch(675));
    shop.report("linear ", 111, shop.linearSearch(111));

    shop.sortPrices();
    cout << "sorted : ";
    shop.display();
    shop.report("binary ", 675, shop.binarySearch(675));
    shop.report("binary ", 990, shop.binarySearch(990));
    shop.report("binary ", 111, shop.binarySearch(111));

    PriceLookup closed;
    closed.display();
    closed.report("linear ", 500, closed.linearSearch(500));

    system("pause");
    return 0;
}
