// KEYWORDS: level order traversal binary tree spiral zigzag complete full nodes per level breadth first tree
#include <iostream>
#include <string>

struct TreeNode {
    int data;
    TreeNode* left;
    TreeNode* right;

    TreeNode(int value) {
        data = value;
        left = NULL;
        right = NULL;
    }
};

class LevelTree {
private:
    TreeNode* root;

    void destroy(TreeNode* node) {
        if (node == NULL) {
            return;
        }
        destroy(node->left);
        destroy(node->right);
        delete node;
    }

    int heightOf(TreeNode* node) const {
        if (node == NULL) {
            return 0;
        }
        int leftHeight = heightOf(node->left);
        int rightHeight = heightOf(node->right);
        return 1 + (leftHeight > rightHeight ? leftHeight : rightHeight);
    }

    void printGivenLevel(TreeNode* node, int level, bool leftToRight) const {
        if (node == NULL) {
            return;
        }
        if (level == 1) {
            std::cout << node->data << " ";
            return;
        }
        if (leftToRight) {
            printGivenLevel(node->left, level - 1, leftToRight);
            printGivenLevel(node->right, level - 1, leftToRight);
        } else {
            printGivenLevel(node->right, level - 1, leftToRight);
            printGivenLevel(node->left, level - 1, leftToRight);
        }
    }

public:
    LevelTree() {
        root = NULL;
    }

    ~LevelTree() {
        destroy(root);
    }

    void buildSample() {
        root = new TreeNode(1);
        root->left = new TreeNode(2);
        root->right = new TreeNode(3);
        root->left->left = new TreeNode(4);
        root->left->right = new TreeNode(5);
        root->right->left = new TreeNode(6);
        root->right->right = new TreeNode(7);
        root->left->left->left = new TreeNode(8);
    }

    void levelOrder() const {
        if (root == NULL) {
            return;
        }
        int totalLevels = heightOf(root);
        std::cout << "Level order: ";
        for (int level = 1; level <= totalLevels; level++) {
            printGivenLevel(root, level, true);
        }
        std::cout << std::endl;
    }

    void levelByLevel() const {
        if (root == NULL) {
            return;
        }
        int totalLevels = heightOf(root);
        for (int level = 1; level <= totalLevels; level++) {
            std::cout << "Level " << level << " : ";
            printGivenLevel(root, level, true);
            std::cout << std::endl;
        }
    }

    void spiralOrder() const {
        if (root == NULL) {
            return;
        }
        int totalLevels = heightOf(root);
        std::cout << "Spiral order: ";
        for (int level = 1; level <= totalLevels; level++) {
            printGivenLevel(root, level, level % 2 == 1);
        }
        std::cout << std::endl;
    }

    int height() const {
        return heightOf(root);
    }

    int countAtLevel(int level) const {
        return countLevel(root, level);
    }

    int countLevel(TreeNode* node, int level) const {
        if (node == NULL) {
            return 0;
        }
        if (level == 1) {
            return 1;
        }
        return countLevel(node->left, level - 1) + countLevel(node->right, level - 1);
    }

    bool isFullTree() const {
        return checkFull(root);
    }

    bool checkFull(TreeNode* node) const {
        if (node == NULL) {
            return true;
        }
        if (node->left == NULL && node->right == NULL) {
            return true;
        }
        if (node->left != NULL && node->right != NULL) {
            return checkFull(node->left) && checkFull(node->right);
        }
        return false;
    }

    void printLeaves() const {
        std::cout << "Leaves: ";
        printLeafNodes(root);
        std::cout << std::endl;
    }

    void printLeafNodes(TreeNode* node) const {
        if (node == NULL) {
            return;
        }
        if (node->left == NULL && node->right == NULL) {
            std::cout << node->data << " ";
            return;
        }
        printLeafNodes(node->left);
        printLeafNodes(node->right);
    }
};

int main() {
    LevelTree tree;
    tree.buildSample();

    std::cout << "Height: " << tree.height() << std::endl;
    tree.levelOrder();
    tree.levelByLevel();
    tree.spiralOrder();
    tree.printLeaves();
    std::cout << "Nodes on level 2: " << tree.countAtLevel(2) << std::endl;
    std::cout << "Nodes on level 3: " << tree.countAtLevel(3) << std::endl;
    std::cout << "Is full tree    : " << (tree.isFullTree() ? "yes" : "no") << std::endl;

    system("pause");
    return 0;
}
