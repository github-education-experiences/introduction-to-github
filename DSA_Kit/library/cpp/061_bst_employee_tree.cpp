// KEYWORDS: bst employee id insert search delete tree traversal
// Employee id search tree
// Scenario: Employee id search tree. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class EmployeeTreeNode {
public:
    int key;
    EmployeeTreeNode* left;
    EmployeeTreeNode* right;

    EmployeeTreeNode(int value) {
        key = value;
        left = NULL;
        right = NULL;
    }
};

class EmployeeTree {
private:
    EmployeeTreeNode* root;

    EmployeeTreeNode* insertNode(EmployeeTreeNode* current, int value) {
        // Smaller keys go left, larger keys go right: that is the whole tree.
        if (current == NULL) {
            return new EmployeeTreeNode(value);
        }
        if (value < current->key) {
            current->left = insertNode(current->left, value);
        } else if (value > current->key) {
            current->right = insertNode(current->right, value);
        } else {
            cout << "Duplicate key ignored: " << value << endl;
        }
        return current;
    }

    EmployeeTreeNode* findMinNode(EmployeeTreeNode* current) {
        while (current != NULL && current->left != NULL) {
            current = current->left;
        }
        return current;
    }

    EmployeeTreeNode* deleteNode(EmployeeTreeNode* current, int value) {
        if (current == NULL) {
            return NULL;
        }
        if (value < current->key) {
            current->left = deleteNode(current->left, value);
        } else if (value > current->key) {
            current->right = deleteNode(current->right, value);
        } else {
            if (current->left == NULL) {
                EmployeeTreeNode* right = current->right;
                delete current;
                return right;
            }
            if (current->right == NULL) {
                EmployeeTreeNode* left = current->left;
                delete current;
                return left;
            }
            EmployeeTreeNode* successor = findMinNode(current->right);
            current->key = successor->key;
            current->right = deleteNode(current->right, successor->key);
        }
        return current;
    }

    void inorderWalk(EmployeeTreeNode* current) {
        if (current == NULL) {
            return;
        }
        inorderWalk(current->left);
        cout << current->key << " ";
        inorderWalk(current->right);
    }

    void preorderWalk(EmployeeTreeNode* current) {
        if (current == NULL) {
            return;
        }
        cout << current->key << " ";
        preorderWalk(current->left);
        preorderWalk(current->right);
    }

    void postorderWalk(EmployeeTreeNode* current) {
        if (current == NULL) {
            return;
        }
        postorderWalk(current->left);
        postorderWalk(current->right);
        cout << current->key << " ";
    }

    int heightOf(EmployeeTreeNode* current) {
        if (current == NULL) {
            return 0;
        }
        int leftHeight = heightOf(current->left);
        int rightHeight = heightOf(current->right);
        return (leftHeight > rightHeight ? leftHeight : rightHeight) + 1;
    }

    int countOf(EmployeeTreeNode* current) {
        if (current == NULL) {
            return 0;
        }
        return 1 + countOf(current->left) + countOf(current->right);
    }

    int leavesOf(EmployeeTreeNode* current) {
        if (current == NULL) {
            return 0;
        }
        if (current->left == NULL && current->right == NULL) {
            return 1;
        }
        return leavesOf(current->left) + leavesOf(current->right);
    }

    void levelWalk(EmployeeTreeNode* current, int level) {
        if (current == NULL) {
            return;
        }
        if (level == 1) {
            cout << current->key << " ";
            return;
        }
        levelWalk(current->left, level - 1);
        levelWalk(current->right, level - 1);
    }

    void destroy(EmployeeTreeNode* current) {
        if (current == NULL) {
            return;
        }
        destroy(current->left);
        destroy(current->right);
        delete current;
    }

public:
    EmployeeTree() {
        // An empty tree is just a NULL root; every operation starts from it.
        root = NULL;
    }

    ~EmployeeTree() {
        destroy(root);
    }

    void insert(int value) {
        root = insertNode(root, value);
    }

    bool search(int value) {
        EmployeeTreeNode* walk = root;
        while (walk != NULL) {
            if (value == walk->key) {
                return true;
            }
            walk = (value < walk->key) ? walk->left : walk->right;
        }
        return false;
    }

    void remove(int value) {
        if (!search(value)) {
            cout << "Value not found, nothing deleted: " << value << endl;
            return;
        }
        root = deleteNode(root, value);
    }

    int minimum() {
        if (root == NULL) {
            cout << "Tree is empty, no minimum" << endl;
            return 0;
        }
        return findMinNode(root)->key;
    }

    int maximum() {
        if (root == NULL) {
            cout << "Tree is empty, no maximum" << endl;
            return 0;
        }
        EmployeeTreeNode* walk = root;
        while (walk->right != NULL) {
            walk = walk->right;
        }
        return walk->key;
    }

    int height() {
        return heightOf(root);
    }

    int count() {
        return countOf(root);
    }

    int leaves() {
        return leavesOf(root);
    }

    void inorder() {
        cout << "Inorder   : ";
        inorderWalk(root);
        cout << endl;
    }

    void preorder() {
        cout << "Preorder  : ";
        preorderWalk(root);
        cout << endl;
    }

    void postorder() {
        cout << "Postorder : ";
        postorderWalk(root);
        cout << endl;
    }

    void levelOrder() {
        // Level order needs the height only; no queue object is created.
        cout << "Level order: ";
        for (int level = 1; level <= height(); level++) {
            levelWalk(root, level);
        }
        cout << endl;
    }
};

int main() {
    EmployeeTree tree;

    tree.insert(60);
    tree.insert(40);
    tree.insert(80);
    tree.insert(30);
    tree.insert(60);
    tree.insert(20);
    tree.insert(80);
    tree.insert(10);
    tree.insert(40);
    tree.insert(70);

    tree.inorder();
    tree.preorder();
    tree.postorder();
    tree.levelOrder();

    cout << "Height: " << tree.height() << endl;
    cout << "Nodes : " << tree.count() << endl;
    cout << "Leaves: " << tree.leaves() << endl;
    cout << "Minimum: " << tree.minimum() << "  Maximum: " << tree.maximum() << endl;

    cout << "Search " << 40 << ": " << (tree.search(40) ? "found" : "not found") << endl;
    cout << "Search 999: " << (tree.search(999) ? "found" : "not found") << endl;

    tree.remove(30);
    tree.remove(999);
    tree.inorder();

    system("pause");
    return 0;
}
