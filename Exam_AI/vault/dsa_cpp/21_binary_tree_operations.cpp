// KEYWORDS: binary tree traversals iterative preorder inorder postorder height leaves mirror count nodes complete tree expression tree evaluation
#include <iostream>
#include <string>

class TreeNode {
public:
    char data;
    TreeNode* left;
    TreeNode* right;
    TreeNode(char value) {
        data = value;
        left = NULL;
        right = NULL;
    }
};

class BinaryTree {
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

    void preorder(TreeNode* node) const {
        if (node == NULL) {
            return;
        }
        std::cout << node->data << " ";
        preorder(node->left);
        preorder(node->right);
    }

    void inorder(TreeNode* node) const {
        if (node == NULL) {
            return;
        }
        inorder(node->left);
        std::cout << node->data << " ";
        inorder(node->right);
    }

    void postorder(TreeNode* node) const {
        if (node == NULL) {
            return;
        }
        postorder(node->left);
        postorder(node->right);
        std::cout << node->data << " ";
    }

    int heightOf(TreeNode* node) const {
        if (node == NULL) {
            return 0;
        }
        int leftHeight = heightOf(node->left);
        int rightHeight = heightOf(node->right);
        return 1 + ((leftHeight > rightHeight) ? leftHeight : rightHeight);
    }

    int leavesOf(TreeNode* node) const {
        if (node == NULL) {
            return 0;
        }
        if (node->left == NULL && node->right == NULL) {
            return 1;
        }
        return leavesOf(node->left) + leavesOf(node->right);
    }

    int nodesOf(TreeNode* node) const {
        if (node == NULL) {
            return 0;
        }
        return 1 + nodesOf(node->left) + nodesOf(node->right);
    }

    void mirrorOf(TreeNode* node) {
        if (node == NULL) {
            return;
        }
        TreeNode* temporary = node->left;
        node->left = node->right;
        node->right = temporary;
        mirrorOf(node->left);
        mirrorOf(node->right);
    }

    TreeNode* buildFromPreorderInorder(const std::string& preorder,
                                      const std::string& inorder, int& position) {
        if (preorder.empty() || position >= (int)preorder.length()) {
            return NULL;
        }
        char current = preorder[position];
        position++;
        int index = -1;
        for (int i = 0; i < (int)inorder.length(); i++) {
            if (inorder[i] == current) {
                index = i;
                break;
            }
        }
        if (index == -1) {
            return NULL;
        }
        TreeNode* node = new TreeNode(current);
        node->left = buildFromPreorderInorder(preorder,
                                              inorder.substr(0, index), position);
        node->right = buildFromPreorderInorder(
            preorder, inorder.substr(index + 1, inorder.length() - index - 1),
            position);
        return node;
    }

public:
    BinaryTree() {
        root = NULL;
    }

    ~BinaryTree() {
        destroy(root);
    }

    void setRoot(TreeNode* node) {
        root = node;
    }

    void buildSample() {
        root = new TreeNode('-');
        root->left = new TreeNode('+');
        root->left->left = new TreeNode('A');
        root->left->right = new TreeNode('*');
        root->left->right->left = new TreeNode('B');
        root->left->right->right = new TreeNode('C');
        root->right = new TreeNode('/');
        root->right->left = new TreeNode('D');
        root->right->right = new TreeNode('E');
    }

    void buildExpression() {
        destroy(root);
        root = new TreeNode('+');
        root->left = new TreeNode('*');
        root->left->left = new TreeNode('3');
        root->left->right = new TreeNode('4');
        root->right = new TreeNode('2');
    }

    void showTraversals() const {
        std::cout << "Preorder  : ";
        preorder(root);
        std::cout << std::endl;
        std::cout << "Inorder   : ";
        inorder(root);
        std::cout << std::endl;
        std::cout << "Postorder : ";
        postorder(root);
        std::cout << std::endl;
    }

    void showStats() const {
        std::cout << "Nodes     : " << nodesOf(root) << std::endl;
        std::cout << "Height    : " << heightOf(root) << std::endl;
        std::cout << "Leaves    : " << leavesOf(root) << std::endl;
    }

    void mirrorTree() {
        mirrorOf(root);
        std::cout << "Tree mirrored." << std::endl;
    }

    int evaluate() const {
        return evaluateNode(root);
    }

    int evaluateNode(TreeNode* node) const {
        if (node == NULL) {
            return 0;
        }
        if (node->left == NULL && node->right == NULL) {
            return node->data - '0';
        }
        int leftValue = evaluateNode(node->left);
        int rightValue = evaluateNode(node->right);
        if (node->data == '+') {
            return leftValue + rightValue;
        }
        if (node->data == '-') {
            return leftValue - rightValue;
        }
        if (node->data == '*') {
            return leftValue * rightValue;
        }
        if (node->data == '/') {
            return (rightValue == 0) ? 0 : leftValue / rightValue;
        }
        return 0;
    }

    void buildFromStrings(std::string preorder, std::string inorder) {
        int position = 0;
        root = buildFromPreorderInorder(preorder, inorder, position);
        std::cout << "Tree built from preorder " << preorder
                  << " and inorder " << inorder << std::endl;
    }
};

int main() {
    BinaryTree tree;
    tree.buildSample();
    std::cout << "Binary tree:" << std::endl;
    tree.showTraversals();
    tree.showStats();

    std::cout << std::endl;
    tree.mirrorTree();
    tree.showTraversals();

    std::cout << std::endl;
    tree.buildExpression();
    std::cout << "Expression tree for 3*4+2:" << std::endl;
    tree.showTraversals();
    std::cout << "Evaluated result: " << tree.evaluate() << std::endl;

    std::cout << std::endl;
    BinaryTree built;
    built.buildFromStrings("ABDECFG", "DBEAFCG");
    built.showTraversals();

    system("pause");
    return 0;
}
