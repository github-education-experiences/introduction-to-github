// KEYWORDS: binary search tree bst avl self balancing rotation height balance factor insert delete inorder preorder postorder level order
#include <iostream>
#include <string>

class TreeNode {
public:
    int data;
    TreeNode* left;
    TreeNode* right;
    int height;
    TreeNode(int value) {
        data = value;
        left = NULL;
        right = NULL;
        height = 1;
    }
};

class SearchTree {
private:
    TreeNode* root;
    bool avlMode;

    int nodeHeight(TreeNode* node) const {
        return (node == NULL) ? 0 : node->height;
    }

    int maxValue(int a, int b) const {
        return (a > b) ? a : b;
    }

    void updateHeight(TreeNode* node) {
        if (node != NULL) {
            node->height = 1 + maxValue(nodeHeight(node->left), nodeHeight(node->right));
        }
    }

    int balanceFactor(TreeNode* node) const {
        return (node == NULL) ? 0 : nodeHeight(node->left) - nodeHeight(node->right);
    }

    TreeNode* rotateRight(TreeNode* y) {
        TreeNode* x = y->left;
        TreeNode* middle = x->right;
        x->right = y;
        y->left = middle;
        updateHeight(y);
        updateHeight(x);
        return x;
    }

    TreeNode* rotateLeft(TreeNode* x) {
        TreeNode* y = x->right;
        TreeNode* middle = y->left;
        y->left = x;
        x->right = middle;
        updateHeight(x);
        updateHeight(y);
        return y;
    }

    TreeNode* rebalance(TreeNode* node) {
        if (node == NULL) {
            return NULL;
        }
        updateHeight(node);
        int balance = balanceFactor(node);
        if (balance > 1) {
            if (balanceFactor(node->left) < 0) {
                node->left = rotateLeft(node->left);
            }
            return rotateRight(node);
        }
        if (balance < -1) {
            if (balanceFactor(node->right) > 0) {
                node->right = rotateRight(node->right);
            }
            return rotateLeft(node);
        }
        return node;
    }

    TreeNode* insertNode(TreeNode* node, int value) {
        if (node == NULL) {
            return new TreeNode(value);
        }
        if (value < node->data) {
            node->left = insertNode(node->left, value);
        } else if (value > node->data) {
            node->right = insertNode(node->right, value);
        } else {
            return node;
        }
        if (avlMode) {
            return rebalance(node);
        }
        updateHeight(node);
        return node;
    }

    TreeNode* minNode(TreeNode* node) const {
        while (node != NULL && node->left != NULL) {
            node = node->left;
        }
        return node;
    }

    TreeNode* deleteNode(TreeNode* node, int value) {
        if (node == NULL) {
            return NULL;
        }
        if (value < node->data) {
            node->left = deleteNode(node->left, value);
        } else if (value > node->data) {
            node->right = deleteNode(node->right, value);
        } else {
            if (node->left == NULL || node->right == NULL) {
                TreeNode* child = (node->left != NULL) ? node->left : node->right;
                delete node;
                return child;
            }
            TreeNode* successor = minNode(node->right);
            node->data = successor->data;
            node->right = deleteNode(node->right, successor->data);
        }
        if (avlMode) {
            return rebalance(node);
        }
        updateHeight(node);
        return node;
    }

    void inorder(TreeNode* node) const {
        if (node == NULL) {
            return;
        }
        inorder(node->left);
        std::cout << node->data << " ";
        inorder(node->right);
    }

    void preorder(TreeNode* node) const {
        if (node == NULL) {
            return;
        }
        std::cout << node->data << " ";
        preorder(node->left);
        preorder(node->right);
    }

    void postorder(TreeNode* node) const {
        if (node == NULL) {
            return;
        }
        postorder(node->left);
        postorder(node->right);
        std::cout << node->data << " ";
    }

    void destroy(TreeNode* node) {
        if (node == NULL) {
            return;
        }
        destroy(node->left);
        destroy(node->right);
        delete node;
    }

public:
    SearchTree(bool useAvl) {
        root = NULL;
        avlMode = useAvl;
    }

    ~SearchTree() {
        destroy(root);
    }

    void insert(int value) {
        root = insertNode(root, value);
    }

    void remove(int value) {
        root = deleteNode(root, value);
    }

    bool search(int value) const {
        TreeNode* current = root;
        while (current != NULL) {
            if (value == current->data) {
                return true;
            }
            current = (value < current->data) ? current->left : current->right;
        }
        return false;
    }

    int height() const {
        return nodeHeight(root);
    }

    int findMin() const {
        TreeNode* node = minNode(root);
        return (node == NULL) ? -1 : node->data;
    }

    int findMax() const {
        TreeNode* current = root;
        if (current == NULL) {
            return -1;
        }
        while (current->right != NULL) {
            current = current->right;
        }
        return current->data;
    }

    void inorder() const {
        std::cout << "Inorder:   ";
        inorder(root);
        std::cout << std::endl;
    }

    void preorder() const {
        std::cout << "Preorder:  ";
        preorder(root);
        std::cout << std::endl;
    }

    void postorder() const {
        std::cout << "Postorder: ";
        postorder(root);
        std::cout << std::endl;
    }

    void levelOrder() const {
        std::cout << "Level:     ";
        if (root == NULL) {
            std::cout << "empty" << std::endl;
            return;
        }
        TreeNode* queue[200];
        int front = 0;
        int rear = 0;
        queue[rear] = root;
        rear++;
        while (front < rear) {
            TreeNode* current = queue[front];
            front++;
            std::cout << current->data << " ";
            if (current->left != NULL && rear < 200) {
                queue[rear] = current->left;
                rear++;
            }
            if (current->right != NULL && rear < 200) {
                queue[rear] = current->right;
                rear++;
            }
        }
        std::cout << std::endl;
    }

    void printBalance() const {
        std::cout << "Root balance factor: " << balanceFactor(root)
                  << ", tree height: " << height() << std::endl;
    }

    bool isEmpty() const {
        return root == NULL;
    }
};

int main() {
    int values[10] = {50, 30, 70, 20, 40, 60, 80, 10, 25, 65};

    std::cout << "=== BST MODE ===" << std::endl;
    SearchTree bst(false);
    for (int i = 0; i < 10; i++) {
        bst.insert(values[i]);
    }
    bst.inorder();
    bst.preorder();
    bst.postorder();
    bst.levelOrder();
    bst.printBalance();
    std::cout << "Search 40: " << (bst.search(40) ? "found" : "missing") << std::endl;
    std::cout << "Min: " << bst.findMin() << " Max: " << bst.findMax() << std::endl;
    bst.remove(30);
    std::cout << "After deleting 30:" << std::endl;
    bst.inorder();
    bst.levelOrder();

    std::cout << "\n=== AVL MODE (sorted insert) ===" << std::endl;
    SearchTree avl(true);
    int sortedValues[8] = {10, 20, 30, 40, 50, 60, 70, 80};
    for (int i = 0; i < 8; i++) {
        avl.insert(sortedValues[i]);
    }
    avl.inorder();
    avl.preorder();
    avl.postorder();
    avl.levelOrder();
    avl.printBalance();
    avl.remove(40);
    std::cout << "After deleting 40:" << std::endl;
    avl.inorder();
    avl.levelOrder();
    avl.printBalance();

    system("pause");
    return 0;
}
