// KEYWORDS: bst library book catalogue code insert search delete traversal
// Library catalogue by book code
// Scenario: Library catalogue by book code. The structure itself is the standard one the paper expects; rename the class and the data to match the question.
#include <iostream>

using namespace std;

class CatalogTreeNode {
public:
    int key;
    CatalogTreeNode* left;
    CatalogTreeNode* right;

    CatalogTreeNode(int value) {
        key = value;
        left = NULL;
        right = NULL;
    }
};

class CatalogTree {
private:
    CatalogTreeNode* root;

    CatalogTreeNode* insertNode(CatalogTreeNode* current, int value) {
        // Smaller keys go left, larger keys go right: that is the whole tree.
        if (current == NULL) {
            return new CatalogTreeNode(value);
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

    CatalogTreeNode* findMinNode(CatalogTreeNode* current) {
        while (current != NULL && current->left != NULL) {
            current = current->left;
        }
        return current;
    }

    CatalogTreeNode* deleteNode(CatalogTreeNode* current, int value) {
        if (current == NULL) {
            return NULL;
        }
        if (value < current->key) {
            current->left = deleteNode(current->left, value);
        } else if (value > current->key) {
            current->right = deleteNode(current->right, value);
        } else {
            if (current->left == NULL) {
                CatalogTreeNode* right = current->right;
                delete current;
                return right;
            }
            if (current->right == NULL) {
                CatalogTreeNode* left = current->left;
                delete current;
                return left;
            }
            CatalogTreeNode* successor = findMinNode(current->right);
            current->key = successor->key;
            current->right = deleteNode(current->right, successor->key);
        }
        return current;
    }

    void inorderWalk(CatalogTreeNode* current) {
        if (current == NULL) {
            return;
        }
        inorderWalk(current->left);
        cout << current->key << " ";
        inorderWalk(current->right);
    }

    void preorderWalk(CatalogTreeNode* current) {
        if (current == NULL) {
            return;
        }
        cout << current->key << " ";
        preorderWalk(current->left);
        preorderWalk(current->right);
    }

    void postorderWalk(CatalogTreeNode* current) {
        if (current == NULL) {
            return;
        }
        postorderWalk(current->left);
        postorderWalk(current->right);
        cout << current->key << " ";
    }

    int heightOf(CatalogTreeNode* current) {
        if (current == NULL) {
            return 0;
        }
        int leftHeight = heightOf(current->left);
        int rightHeight = heightOf(current->right);
        return (leftHeight > rightHeight ? leftHeight : rightHeight) + 1;
    }

    int countOf(CatalogTreeNode* current) {
        if (current == NULL) {
            return 0;
        }
        return 1 + countOf(current->left) + countOf(current->right);
    }

    int leavesOf(CatalogTreeNode* current) {
        if (current == NULL) {
            return 0;
        }
        if (current->left == NULL && current->right == NULL) {
            return 1;
        }
        return leavesOf(current->left) + leavesOf(current->right);
    }

    void levelWalk(CatalogTreeNode* current, int level) {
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

    void destroy(CatalogTreeNode* current) {
        if (current == NULL) {
            return;
        }
        destroy(current->left);
        destroy(current->right);
        delete current;
    }

public:
    CatalogTree() {
        // An empty tree is just a NULL root; every operation starts from it.
        root = NULL;
    }

    ~CatalogTree() {
        destroy(root);
    }

    void insert(int value) {
        root = insertNode(root, value);
    }

    bool search(int value) {
        CatalogTreeNode* walk = root;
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
        CatalogTreeNode* walk = root;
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
    CatalogTree tree;

    tree.insert(500);
    tree.insert(300);
    tree.insert(700);
    tree.insert(200);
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

    cout << "Search " << 300 << ": " << (tree.search(300) ? "found" : "not found") << endl;
    cout << "Search 999: " << (tree.search(999) ? "found" : "not found") << endl;

    tree.remove(200);
    tree.remove(999);
    tree.inorder();

    system("pause");
    return 0;
}
