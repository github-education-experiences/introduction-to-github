// TEMPLATE: binary search tree (insert, delete, search, all traversals, height)
// Keywords: bst, binary search tree, inorder, preorder, postorder, level order, height
// No scenario: complete class plus main() exercising every operation.
#include <iostream>
#include <queue>
using namespace std;

struct Node {
    int data;
    Node* left;
    Node* right;
    Node(int value) : data(value), left(NULL), right(NULL) {}
};

class BST {
private:
    Node* root;
    int count;

    Node* insertNode(Node* node, int value) {
        if (node == NULL) return new Node(value);
        if (value < node->data) node->left = insertNode(node->left, value);
        else if (value > node->data) node->right = insertNode(node->right, value);
        return node;                 // equal key: the paper usually ignores duplicates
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
            if (node->left == NULL && node->right == NULL) { delete node; return NULL; }
            if (node->left == NULL) { Node* right = node->right; delete node; return right; }
            if (node->right == NULL) { Node* left = node->left; delete node; return left; }
            Node* successor = findMin(node->right);   // two children
            node->data = successor->data;
            node->right = deleteNode(node->right, successor->data);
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
        cout << node->data << " ";
        preorder(node->left);
        preorder(node->right);
    }

    void postorder(Node* node) const {
        if (node == NULL) return;
        postorder(node->left);
        postorder(node->right);
        cout << node->data << " ";
    }

    int heightOf(Node* node) const {
        if (node == NULL) return 0;
        int left = heightOf(node->left);
        int right = heightOf(node->right);
        return 1 + (left > right ? left : right);
    }

    int countNodes(Node* node) const {
        if (node == NULL) return 0;
        return 1 + countNodes(node->left) + countNodes(node->right);
    }

    void destroy(Node* node) {
        if (node == NULL) return;
        destroy(node->left);
        destroy(node->right);
        delete node;
    }

public:
    BST() { root = NULL; count = 0; }
    ~BST() { destroy(root); }

    bool isEmpty() const { return root == NULL; }

    void insert(int value) { root = insertNode(root, value); count++; }
    void remove(int value) { root = deleteNode(root, value); count--; }
    bool search(int value) const {
        Node* walk = root;
        while (walk != NULL) {
            if (value == walk->data) return true;
            walk = (value < walk->data) ? walk->left : walk->right;
        }
        return false;
    }

    void inorder()   const { cout << "inorder   : "; inorder(root);   cout << endl; }
    void preorder()  const { cout << "preorder  : "; preorder(root);  cout << endl; }
    void postorder() const { cout << "postorder : "; postorder(root); cout << endl; }

    void levelOrder() const {
        cout << "level     : ";
        if (root == NULL) { cout << endl; return; }
        queue<Node*> line;
        line.push(root);
        while (!line.empty()) {
            Node* node = line.front(); line.pop();
            cout << node->data << " ";
            if (node->left) line.push(node->left);
            if (node->right) line.push(node->right);
        }
        cout << endl;
    }

    int height() const { return heightOf(root); }
    int size()   const { return countNodes(root); }
    int minimum() const { return root ? findMin(root)->data : -1; }
    int maximum() const {
        Node* walk = root;
        if (walk == NULL) return -1;
        while (walk->right != NULL) walk = walk->right;
        return walk->data;
    }
};

int main() {
    BST tree;
    int values[] = {50, 30, 70, 20, 40, 60, 80, 35};
    for (int i = 0; i < 8; i++) tree.insert(values[i]);

    tree.inorder();
    tree.preorder();
    tree.postorder();
    tree.levelOrder();
    cout << "height       : " << tree.height() << endl;
    cout << "size         : " << tree.size() << endl;
    cout << "min / max    : " << tree.minimum() << " / " << tree.maximum() << endl;
    cout << "search 40    : " << (tree.search(40) ? "found" : "not found") << endl;
    cout << "search 45    : " << (tree.search(45) ? "found" : "not found") << endl;

    cout << "delete leaf 35" << endl;      tree.remove(35);  tree.inorder();

    tree.insert(45);
    tree.remove(45);
    cout << "delete one child 20" << endl; tree.remove(20);  tree.inorder();
    cout << "delete two children 30" << endl; tree.remove(30); tree.inorder();
    cout << "size now     : " << tree.size() << endl;
    system("pause");
    return 0;
}
