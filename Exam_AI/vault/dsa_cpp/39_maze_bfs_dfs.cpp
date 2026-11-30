// KEYWORDS: maze grid bfs distances shortest route count dfs path visited cells 6x6 up right down left
#include <iostream>
#include <string>

const int ROWS = 6;
const int COLS = 6;

class Maze {
private:
    int grid[ROWS][COLS];
    int dist[ROWS][COLS];
    int parentRow[ROWS][COLS];
    int parentCol[ROWS][COLS];
    bool visited[ROWS][COLS];
    int visitedCount;

    bool open(int row, int col) const {
        return row >= 0 && row < ROWS && col >= 0 && col < COLS && grid[row][col] == 0;
    }

    void walk(int row, int col, int& length) {
        if (row == 0 && col == 0) {
            length++;
            return;
        }
        walk(parentRow[row][col], parentCol[row][col], length);
        length++;
    }

public:
    Maze() {
        int layout[ROWS][COLS] = {
            {0, 0, 0, 1, 0, 0},
            {1, 1, 0, 1, 0, 1},
            {0, 0, 0, 0, 0, 0},
            {0, 1, 1, 1, 1, 0},
            {0, 1, 0, 0, 0, 0},
            {0, 0, 0, 1, 1, 0}
        };
        for (int i = 0; i < ROWS; i++) {
            visitedCount = 0;
            for (int j = 0; j < COLS; j++) {
                grid[i][j] = layout[i][j];
                dist[i][j] = -1;
                visited[i][j] = false;
                parentRow[i][j] = -1;
                parentCol[i][j] = -1;
            }
        }
    }

    void display() const {
        for (int i = 0; i < ROWS; i++) {
            for (int j = 0; j < COLS; j++) {
                std::cout << (grid[i][j] ? "#" : ".");
            }
            std::cout << std::endl;
        }
    }

    void displayDistances() const {
        std::cout << "BFS distance of every open cell:" << std::endl;
        for (int i = 0; i < ROWS; i++) {
            for (int j = 0; j < COLS; j++) {
                if (grid[i][j]) {
                    std::cout << " ##";
                } else if (dist[i][j] < 0) {
                    std::cout << "  -";
                } else if (dist[i][j] < 10) {
                    std::cout << "  " << dist[i][j];
                } else {
                    std::cout << " " << dist[i][j];
                }
            }
            std::cout << std::endl;
        }
    }

    int bfs(int startRow, int startCol) {
        int queueRow[ROWS * COLS];
        int queueCol[ROWS * COLS];
        int front = 0;
        int rear = 0;

        int dRow[4] = {-1, 0, 1, 0};
        int dCol[4] = {0, 1, 0, -1};

        for (int i = 0; i < ROWS; i++) {
            for (int j = 0; j < COLS; j++) {
                dist[i][j] = -1;
                visited[i][j] = false;
            }
        }

        dist[startRow][startCol] = 0;
        visited[startRow][startCol] = true;
        queueRow[rear] = startRow;
        queueCol[rear] = startCol;
        rear++;

        while (front < rear) {
            int row = queueRow[front];
            int col = queueCol[front];
            front++;
            for (int direction = 0; direction < 4; direction++) {
                int nextRow = row + dRow[direction];
                int nextCol = col + dCol[direction];
                if (open(nextRow, nextCol) && !visited[nextRow][nextCol]) {
                    visited[nextRow][nextCol] = true;
                    dist[nextRow][nextCol] = dist[row][col] + 1;
                    parentRow[nextRow][nextCol] = row;
                    parentCol[nextRow][nextCol] = col;
                    queueRow[rear] = nextRow;
                    queueCol[rear] = nextCol;
                    rear++;
                }
            }
        }
        return dist[ROWS - 1][COLS - 1];
    }

    void countShortestRoutes() const {
        int ways[ROWS][COLS];
        for (int i = 0; i < ROWS; i++) {
            for (int j = 0; j < COLS; j++) {
                ways[i][j] = 0;
            }
        }
        ways[0][0] = 1;
        int dRow[4] = {-1, 0, 1, 0};
        int dCol[4] = {0, 1, 0, -1};
        for (int step = 0; step <= dist[ROWS - 1][COLS - 1]; step++) {
            for (int i = 0; i < ROWS; i++) {
                for (int j = 0; j < COLS; j++) {
                    if (dist[i][j] != step || grid[i][j]) {
                        continue;
                    }
                    for (int direction = 0; direction < 4; direction++) {
                        int previousRow = i + dRow[direction];
                        int previousCol = j + dCol[direction];
                        if (open(previousRow, previousCol) && dist[previousRow][previousCol] == step - 1) {
                            ways[i][j] += ways[previousRow][previousCol];
                        }
                    }
                }
            }
        }
        std::cout << "Number of shortest routes S -> E: "
                  << ways[ROWS - 1][COLS - 1] << std::endl;
    }

    void printRoute() const {
        if (dist[ROWS - 1][COLS - 1] < 0) {
            std::cout << "No route" << std::endl;
            return;
        }
        int row = ROWS - 1;
        int col = COLS - 1;
        std::cout << "Shortest route: ";
        while (!(row == 0 && col == 0)) {
            std::cout << "(" << row << "," << col << ") <- ";
            int previousRow = parentRow[row][col];
            int previousCol = parentCol[row][col];
            row = previousRow;
            col = previousCol;
        }
        std::cout << "(0,0)" << std::endl;
    }

    int dfsFirstRoute(int startRow, int startCol, int goalRow, int goalCol) {
        int dRow[4] = {1, 0, 0, -1};
        int dCol[4] = {0, -1, 1, 0};
        for (int i = 0; i < ROWS; i++) {
            for (int j = 0; j < COLS; j++) {
                visited[i][j] = false;
            }
        }
        visitedCount = 0;
        int length = 0;
        bool found = search(startRow, startCol, goalRow, goalCol, dRow, dCol, length);
        if (!found) {
            std::cout << "DFS found no route" << std::endl;
            return -1;
        }
        return length - 1;
    }

    int cellsVisited() const {
        return visitedCount;
    }

    bool search(int row, int col, int goalRow, int goalCol,
                int dRow[], int dCol[], int& length) {
        visited[row][col] = true;
        visitedCount++;
        length++;
        if (row == goalRow && col == goalCol) {
            return true;
        }
        for (int direction = 0; direction < 4; direction++) {
            int nextRow = row + dRow[direction];
            int nextCol = col + dCol[direction];
            if (open(nextRow, nextCol) && !visited[nextRow][nextCol]) {
                if (search(nextRow, nextCol, goalRow, goalCol, dRow, dCol, length)) {
                    std::cout << "(" << nextRow << "," << nextCol << ") <- ";
                    return true;
                }
            }
        }
        length--;
        return false;
    }
};

int main() {
    Maze maze;
    std::cout << "6x6 maze (# is a blocked cell):" << std::endl;
    maze.display();

    std::cout << std::endl;
    int distance = maze.bfs(0, 0);
    maze.displayDistances();
    std::cout << "Shortest distance S(0,0) -> E(5,5): " << distance << std::endl;
    maze.countShortestRoutes();
    maze.printRoute();

    std::cout << std::endl;
    int dfsLength = maze.dfsFirstRoute(0, 0, 5, 5);
    std::cout << "(0,0)" << std::endl;
    std::cout << "DFS route length: " << dfsLength
              << "   cells visited before stopping: " << maze.cellsVisited() << std::endl;
    std::cout << "Why DFS is longer: it follows the first open neighbour until it is"
              << " stuck, so it can reach E by a winding route; only BFS guarantees"
              << " the smallest number of steps." << std::endl;

    system("pause");
    return 0;
}
