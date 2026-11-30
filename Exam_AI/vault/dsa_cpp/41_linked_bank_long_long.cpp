// KEYWORDS: linked list long long bank transactions duplicate removal stable reorder second largest distinct negative amounts system design
#include <iostream>
#include <string>

struct Transaction {
    long long transactionId;
    long long accountNumber;
    long long amount;
    long long timestamp;
    std::string type;
    Transaction* next;

    Transaction(long long id, long long account, long long value,
                long long time, std::string kind) {
        transactionId = id;
        accountNumber = account;
        amount = value;
        timestamp = time;
        type = kind;
        next = NULL;
    }
};

class TransactionList {
private:
    Transaction* head;
    int count;

public:
    TransactionList() {
        head = NULL;
        count = 0;
    }

    ~TransactionList() {
        Transaction* current = head;
        while (current != NULL) {
            Transaction* next = current->next;
            delete current;
            current = next;
        }
    }

    void add(long long id, long long account, long long amount,
             long long timestamp, std::string type) {
        Transaction* node = new Transaction(id, account, amount, timestamp, type);
        if (head == NULL) {
            head = node;
        } else {
            Transaction* current = head;
            while (current->next != NULL) {
                current = current->next;
            }
            current->next = node;
        }
        count++;
    }

    bool removeById(long long id) {
        Transaction* current = head;
        Transaction* previous = NULL;
        while (current != NULL) {
            if (current->transactionId == id) {
                if (previous == NULL) {
                    head = current->next;
                } else {
                    previous->next = current->next;
                }
                delete current;
                count--;
                return true;
            }
            previous = current;
            current = current->next;
        }
        return false;
    }

    Transaction* search(long long id) const {
        Transaction* current = head;
        while (current != NULL) {
            if (current->transactionId == id) {
                return current;
            }
            current = current->next;
        }
        return NULL;
    }

    void printByAccount(long long account) const {
        std::cout << "Transactions of account " << account << ":" << std::endl;
        Transaction* current = head;
        bool any = false;
        while (current != NULL) {
            if (current->accountNumber == account) {
                std::cout << "  id " << current->transactionId
                          << "  amount " << current->amount
                          << "  type " << current->type << std::endl;
                any = true;
            }
            current = current->next;
        }
        if (!any) {
            std::cout << "  none" << std::endl;
        }
    }

    long long total() const {
        long long sum = 0;
        Transaction* current = head;
        while (current != NULL) {
            sum += current->amount;
            current = current->next;
        }
        return sum;
    }

    void largestTwo() const {
        long long largest = 0;
        long long second = 0;
        bool firstFound = false;
        bool secondFound = false;
        Transaction* current = head;
        while (current != NULL) {
            long long value = current->amount;
            if (!firstFound || value > largest) {
                if (firstFound && value != largest) {
                    second = largest;
                    secondFound = true;
                }
                largest = value;
                firstFound = true;
            } else if (value != largest && (!secondFound || value > second)) {
                second = value;
                secondFound = true;
            }
            current = current->next;
        }
        std::cout << "Largest amount: " << largest << std::endl;
        std::cout << "Second largest distinct amount: ";
        if (secondFound) {
            std::cout << second << std::endl;
        } else {
            std::cout << "does not exist" << std::endl;
        }
    }

    void removeDuplicateIds() {
        Transaction* current = head;
        int removed = 0;
        while (current != NULL) {
            Transaction* runner = current;
            while (runner->next != NULL) {
                if (runner->next->transactionId == current->transactionId) {
                    Transaction* duplicate = runner->next;
                    runner->next = duplicate->next;
                    delete duplicate;
                    count--;
                    removed++;
                } else {
                    runner = runner->next;
                }
            }
            current = current->next;
        }
        std::cout << "Removed " << removed << " duplicate transaction id(s)." << std::endl;
    }

    void stableReorderByType() {
        const std::string types[3] = {"DEPOSIT", "WITHDRAW", "FEE"};
        Transaction* newHead = NULL;
        Transaction* newTail = NULL;
        for (int t = 0; t < 3; t++) {
            Transaction* current = head;
            while (current != NULL) {
                if (current->type == types[t]) {
                    Transaction* copy = new Transaction(current->transactionId,
                                                       current->accountNumber,
                                                       current->amount,
                                                       current->timestamp,
                                                       current->type);
                    if (newHead == NULL) {
                        newHead = copy;
                        newTail = copy;
                    } else {
                        newTail->next = copy;
                        newTail = copy;
                    }
                }
                current = current->next;
            }
        }
        Transaction* current = head;
        while (current != NULL) {
            Transaction* next = current->next;
            delete current;
            current = next;
        }
        head = newHead;
        std::cout << "Reordered by type, original order kept inside each type." << std::endl;
    }

    void display(std::string label) const {
        std::cout << label << " (" << count << " records):" << std::endl;
        Transaction* current = head;
        while (current != NULL) {
            std::cout << "  id " << current->transactionId
                      << "  acct " << current->accountNumber
                      << "  amount " << current->amount
                      << "  type " << current->type << std::endl;
            current = current->next;
        }
        if (count == 0) {
            std::cout << "  empty list" << std::endl;
        }
    }
};

int main() {
    TransactionList bank;
    bank.add(9000000001LL, 4411, 15000, 20261101, "DEPOSIT");
    bank.add(9000000002LL, 4411, -2500, 20261102, "WITHDRAW");
    bank.add(9000000003LL, 7788, 0, 20261102, "FEE");
    bank.add(9000000002LL, 4411, -2500, 20261102, "WITHDRAW");
    bank.add(9000000004LL, 9900, 42000, 20261103, "DEPOSIT");
    bank.add(9000000005LL, 4411, -100, 20261103, "FEE");

    bank.display("Transaction history");
    std::cout << "Total amount: " << bank.total() << std::endl;
    bank.largestTwo();
    std::cout << std::endl;

    Transaction* found = bank.search(9000000004LL);
    if (found != NULL) {
        std::cout << "Search id 9000000004: amount " << found->amount << std::endl;
    }
    bank.printByAccount(4411);
    std::cout << std::endl;

    bank.removeDuplicateIds();
    bank.display("After duplicate removal");
    std::cout << "Total after duplicate removal: " << bank.total() << std::endl;
    std::cout << std::endl;

    bank.stableReorderByType();
    bank.display("Report order");

    std::cout << std::endl;
    std::cout << "Complexity summary (n records):" << std::endl;
    std::cout << "  add at tail            O(n) worst, O(1) with tail pointer" << std::endl;
    std::cout << "  search / remove by id  O(n) worst, O(1) best (head)" << std::endl;
    std::cout << "  duplicate removal      O(n^2) with nested scan, O(1) extra space" << std::endl;
    std::cout << "  stable reorder by type O(n * types), extra list of n nodes" << std::endl;

    system("pause");
    return 0;
}
