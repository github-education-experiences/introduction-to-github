// TEMPLATE: AVL tree (self balancing BST, all four rotations)
// Keywords: avl, balanced tree, ll rr lr rl rotation, balance factor, height balanced
// No scenario: complete class plus main() showing each rotation case.
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* left;
    Node* right;
    int height;
    Node(int value) : data(value), left(NULL), right(NULL), height(1) {}
};

class AVL {
private:
    Node* root;

    int heightOf(Node* node) const { return node == NULL ? 0 : node->height; }
    int balanceOf(Node* node) const {
        return node == NULL ? 0 : heightOf(node->left) - heightOf(node->right);
    }
    int maxOf(int a, int b) const { return a > b ? a : b; }

    void fixHeight(Node* node) { node->height = 1 + maxOf(heightOf(node->left), heightOf(node->right)); }

    Node* rotateRight(Node* y) {       // LL case
        Node* x = y->left;
        Node* middle = x->right;
        x->right = y;
        y->left = middle;
        fixHeight(y);
        fixHeight(x);
        return x;
    }

    Node* rotateLeft(Node* x) {        // RR case
        Node* y = x->right;
        Node* middle = y->left;
        y->left = x;
        x->right = middle;
        fixHeight(x);
        fixHeight(y);
        return y;
    }

    Node* insertNode(Node* node, int value) {
        if (node == NULL) return new Node(value);
        if (value < node->data) node->left = insertNode(node->left, value);
        else if (value > node->data) node->right = insertNode(node->right, value);
        else return node;              // duplicate keys are ignored

        fixHeight(node);
        int balance = balanceOf(node);

        if (balance > 1 && value < node->left->data) return rotateRight(node);          // LL
        if (balance < -1 && value > node->right->data) return rotateLeft(node);         // RR
        if (balance > 1 && value > node->left->data) {                                  // LR
            node->left = rotateLeft(node->left);
            return rotateRight(node);
        }
        if (balance < -1 && value < node->right->data) {                                // RL
            node->right = rotateRight(node->right);
            return rotateLeft(node);
        }
        return node;
    }

    Node* findMin(Node* node) const {
        while (node != NULL && node->left != NULL) node = node->left;
        return node;
    }

    Node* deleteNode(Node* node, int value) {
        if (node == NULL) return NULL;
        if (value < node->data) node->left = deleteNode(node->left, value);
        else if (value > node->data) node->right = deleteNode(node->right, value);
        else {
            if (node->left == NULL || node->right == NULL) {
                Node* child = node->left ? node->left : node->right;
                delete node;
                return child;
            }
            Node* successor = findMin(node->right);
            node->data = successor->data;
            node->right = deleteNode(node->right, successor->data);
        }

        fixHeight(node);
        int balance = balanceOf(node);

        if (balance > 1 && balanceOf(node->left) >= 0) return rotateRight(node);
        if (balance > 1 && balanceOf(node->left) < 0) {
            node->left = rotateLeft(node->left);
            return rotateRight(node);
        }
        if (balance < -1 && balanceOf(node->right) <= 0) return rotateLeft(node);
        if (balance < -1 && balanceOf(node->right) > 0) {
            node->right = rotateRight(node->right);
            return rotateLeft(node);
        }
        return node;
    }

    void inorder(Node* node) const {
        if (node == NULL) return;
        inorder(node->left);
        cout << node->data << " ";
        inorder(node->right);
    }

    void preorder(Node* node) const {
        if (node == NULL) return;
        cout << node->data << "(h" << node->height << ") ";
        preorder(node->left);
        preorder(node->right);
    }

    void destroy(Node* node) {
        if (node == NULL) return;
        destroy(node->left);
        destroy(node->right);
        delete node;
    }

public:
    AVL() { root = NULL; }
    ~AVL() { destroy(root); }

    void insert(int value) { root = insertNode(root, value); }
    void remove(int value) { root = deleteNode(root, value); }

    bool search(int value) const {
        Node* walk = root;
        while (walk != NULL) {
            if (value == walk->data) return true;
            walk = (value < walk->data) ? walk->left : walk->right;
        }
        return false;
    }

    int height() const { return heightOf(root); }
    int balance() const { return balanceOf(root); }
    void inorder()  const { cout << "inorder  : "; inorder(root);  cout << endl; }
    void preorder() const { cout << "preorder : "; preorder(root); cout << endl; }
};

int main() {
    AVL tree;
    cout << "empty tree height: " << tree.height() << endl;

    // LL case: 30 20 10
    tree.insert(30); tree.insert(20); tree.insert(10);
    cout << "LL rotation, root height " << tree.height() << endl;
    tree.inorder();

    // RR case: 10 20 30
    tree.insert(40); tree.insert(50);
    cout << "RR rotation" << endl;
    tree.inorder();

    // LR case: 50 70 60
    tree.insert(70); tree.insert(60);
    cout << "LR rotation" << endl;
    tree.preorder();

    // RL case: 5 15 12
    tree.insert(5); tree.insert(15); tree.insert(12);
    cout << "RL rotation" << endl;
    tree.preorder();
    tree.inorder();

    cout << "height         : " << tree.height() << endl;
    cout << "root balance   : " << tree.balance() << endl;
    cout << "search 12      : " << (tree.search(12) ? "found" : "not found") << endl;

    tree.remove(12);
    tree.remove(70);
    cout << "after deletes  : "; tree.inorder();
    cout << "height         : " << tree.height() << endl;
    system("pause");
    return 0;
}
