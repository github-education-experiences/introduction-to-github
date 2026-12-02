// KEYWORDS: avl dictionary word index balance rotation insert delete
// Balanced dictionary index in an AVL tree
// Scenario: Balanced dictionary index in an AVL tree. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class AVLTreeNode {
public:
    int key;
    AVLTreeNode* left;
    AVLTreeNode* right;
    int height;

    AVLTreeNode(int value) {
        key = value;
        left = NULL;
        right = NULL;
        height = 1;
    }
};

class AVLTree {
private:
    AVLTreeNode* root;

    int heightOf(AVLTreeNode* node) {
        return (node == NULL) ? 0 : node->height;
    }

    int balanceOf(AVLTreeNode* node) {
        // Positive means left heavy, negative means right heavy.
        if (node == NULL) {
            return 0;
        }
        return heightOf(node->left) - heightOf(node->right);
    }

    void updateHeight(AVLTreeNode* node) {
        int leftHeight = heightOf(node->left);
        int rightHeight = heightOf(node->right);
        node->height = (leftHeight > rightHeight ? leftHeight : rightHeight) + 1;
    }

    AVLTreeNode* rotateRight(AVLTreeNode* y) {
        // LL case: y's left child x becomes the new root of this subtree.
        AVLTreeNode* x = y->left;
        AVLTreeNode* middle = x->right;
        x->right = y;
        y->left = middle;
        updateHeight(y);
        updateHeight(x);
        return x;
    }

    AVLTreeNode* rotateLeft(AVLTreeNode* x) {
        // RR case: mirror image of rotateRight.
        AVLTreeNode* y = x->right;
        AVLTreeNode* middle = y->left;
        y->left = x;
        x->right = middle;
        updateHeight(x);
        updateHeight(y);
        return y;
    }

    AVLTreeNode* insertNode(AVLTreeNode* node, int value) {
        if (node == NULL) {
            return new AVLTreeNode(value);
        }
        if (value < node->key) {
            node->left = insertNode(node->left, value);
        } else if (value > node->key) {
            node->right = insertNode(node->right, value);
        } else {
            cout << "Duplicate key ignored: " << value << endl;
            return node;
        }
        updateHeight(node);
        int balance = balanceOf(node);
        if (balance > 1 && value < node->left->key) {
            cout << "LL rotation at " << node->key << endl;
            return rotateRight(node);
        }
        if (balance < -1 && value > node->right->key) {
            cout << "RR rotation at " << node->key << endl;
            return rotateLeft(node);
        }
        if (balance > 1 && value > node->left->key) {
            cout << "LR rotation at " << node->key << endl;
            node->left = rotateLeft(node->left);
            return rotateRight(node);
        }
        if (balance < -1 && value < node->right->key) {
            cout << "RL rotation at " << node->key << endl;
            node->right = rotateRight(node->right);
            return rotateLeft(node);
        }
        return node;
    }

    AVLTreeNode* minNode(AVLTreeNode* node) {
        while (node != NULL && node->left != NULL) {
            node = node->left;
        }
        return node;
    }

    AVLTreeNode* deleteNode(AVLTreeNode* node, int value) {
        if (node == NULL) {
            return NULL;
        }
        if (value < node->key) {
            node->left = deleteNode(node->left, value);
        } else if (value > node->key) {
            node->right = deleteNode(node->right, value);
        } else {
            if (node->left == NULL || node->right == NULL) {
                AVLTreeNode* child = (node->left != NULL) ? node->left : node->right;
                if (child == NULL) {
                    delete node;
                    return NULL;
                }
                *node = *child;
                delete child;
            } else {
                AVLTreeNode* successor = minNode(node->right);
                node->key = successor->key;
                node->right = deleteNode(node->right, successor->key);
            }
        }
        updateHeight(node);
        int balance = balanceOf(node);
        if (balance > 1 && balanceOf(node->left) >= 0) {
            return rotateRight(node);
        }
        if (balance > 1 && balanceOf(node->left) < 0) {
            node->left = rotateLeft(node->left);
            return rotateRight(node);
        }
        if (balance < -1 && balanceOf(node->right) <= 0) {
            return rotateLeft(node);
        }
        if (balance < -1 && balanceOf(node->right) > 0) {
            node->right = rotateRight(node->right);
            return rotateLeft(node);
        }
        return node;
    }

    void inorderWalk(AVLTreeNode* node) {
        if (node == NULL) {
            return;
        }
        inorderWalk(node->left);
        cout << node->key << "(h" << node->height << ") ";
        inorderWalk(node->right);
    }

    void showTree(AVLTreeNode* node, int depth) {
        // Rotated print: right subtree on top, so the tree reads sideways.
        if (node == NULL) {
            return;
        }
        showTree(node->right, depth + 1);
        for (int i = 0; i < depth; i++) {
            cout << "    ";
        }
        cout << node->key << endl;
        showTree(node->left, depth + 1);
    }

    void destroy(AVLTreeNode* node) {
        if (node == NULL) {
            return;
        }
        destroy(node->left);
        destroy(node->right);
        delete node;
    }

public:
    AVLTree() {
        // The tree stays balanced: the height difference never passes one.
        root = NULL;
    }

    ~AVLTree() {
        destroy(root);
    }

    void insert(int value) {
        root = insertNode(root, value);
    }

    void remove(int value) {
        if (!search(value)) {
            cout << "Value not found, nothing deleted: " << value << endl;
            return;
        }
        root = deleteNode(root, value);
    }

    bool search(int value) {
        AVLTreeNode* walk = root;
        while (walk != NULL) {
            if (value == walk->key) {
                return true;
            }
            walk = (value < walk->key) ? walk->left : walk->right;
        }
        return false;
    }

    int height() {
        return heightOf(root);
    }

    int balance() {
        return balanceOf(root);
    }

    int minimum() {
        if (root == NULL) {
            cout << "Tree is empty, no minimum" << endl;
            return 0;
        }
        AVLTreeNode* walk = root;
        while (walk->left != NULL) {
            walk = walk->left;
        }
        return walk->key;
    }

    void inorder() {
        cout << "Inorder: ";
        inorderWalk(root);
        cout << endl;
    }

    void print() {
        cout << "Tree (sideways):" << endl;
        showTree(root, 0);
    }
};

int main() {
    // Each block builds the smallest tree that forces one rotation case.
    AVLTree leftLeft;
    leftLeft.insert(30);
    leftLeft.insert(20);
    leftLeft.insert(10);
    cout << "LL case: "; leftLeft.inorder();

    AVLTree rightRight;
    rightRight.insert(10);
    rightRight.insert(20);
    rightRight.insert(30);
    cout << "RR case: "; rightRight.inorder();

    AVLTree leftRight;
    leftRight.insert(30);
    leftRight.insert(10);
    leftRight.insert(20);
    cout << "LR case: "; leftRight.inorder();

    AVLTree rightLeft;
    rightLeft.insert(10);
    rightLeft.insert(30);
    rightLeft.insert(20);
    cout << "RL case: "; rightLeft.inorder();

    // A larger tree with deletion: the tree rebalances after every change.
    AVLTree tree;
    tree.insert(30);
    tree.insert(20);
    tree.insert(10);
    tree.insert(40);
    tree.insert(50);
    tree.insert(25);
    tree.inorder();
    tree.print();

    tree.remove(40);
    tree.inorder();
    cout << "Height: " << tree.height() << "  Balance: " << tree.balance() << endl;
    cout << "Smallest key: " << tree.minimum() << endl;
    cout << "Search " << 40 << ": " << (tree.search(40) ? "found" : "not found") << endl;
    tree.remove(12345);

    system("pause");
    return 0;
}
