// TEMPLATE: string operations without library shortcuts
// Keywords: string, reverse, palindrome, vowels, frequency, count words, pattern matching
// No scenario: one class holds the text and every operation is a method.
#include <iostream>
#include <string>
using namespace std;

const int ALPHABET = 26;

class StringLab {
private:
    string text;
    int counts[ALPHABET];

    char lower(char c) const {
        if (c >= 'A' && c <= 'Z') return (char)(c + 32);
        return c;
    }

    void countLetters() {
        for (int i = 0; i < ALPHABET; i++) counts[i] = 0;
        for (int i = 0; i < (int)text.size(); i++) {
            char c = lower(text[i]);
            if (c >= 'a' && c <= 'z') counts[c - 'a']++;
        }
    }

public:
    StringLab(const string& value) { text = value; countLetters(); }

    bool isEmpty() const { return text.empty(); }
    int  length()  const { return (int)text.size(); }

    void setText(const string& value) { text = value; countLetters(); }

    string reverse() const {
        string result = text;
        int left = 0, right = (int)result.size() - 1;
        while (left < right) {
            char hold = result[left]; result[left++] = result[right]; result[right--] = hold;
        }
        return result;
    }

    bool isPalindrome() const {
        if (isEmpty()) { cout << "empty string : nothing to check" << endl; return false; }
        int left = 0, right = (int)text.size() - 1;
        while (left < right) {
            if (lower(text[left]) != lower(text[right])) return false;
            left++; right--;
        }
        return true;
    }

    int vowelCount() const {
        int total = 0;
        for (int i = 0; i < (int)text.size(); i++) {
            char c = lower(text[i]);
            if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') total++;
        }
        return total;
    }

    int consonantCount() const {
        int total = 0;
        for (int i = 0; i < (int)text.size(); i++) {
            char c = lower(text[i]);
            if (c >= 'a' && c <= 'z' && c != 'a' && c != 'e' && c != 'i' && c != 'o' && c != 'u')
                total++;
        }
        return total;
    }

    int wordCount() const {
        int total = 0;
        bool inside = false;
        for (int i = 0; i < (int)text.size(); i++) {
            if (text[i] == ' ' || text[i] == '\t') inside = false;
            else if (!inside) { inside = true; total++; }
        }
        return total;
    }

    int countPattern(const string& pattern) const {
        if (pattern.empty() || pattern.size() > text.size()) return 0;
        int total = 0;
        for (int start = 0; start + (int)pattern.size() <= (int)text.size(); start++) {
            bool matched = true;
            for (int k = 0; k < (int)pattern.size(); k++)
                if (text[start + k] != pattern[k]) { matched = false; break; }
            if (matched) total++;
        }
        return total;
    }

    int frequency(char letter) const {
        char c = lower(letter);
        if (c < 'a' || c > 'z') { cout << letter << " is not a letter : not found" << endl; return 0; }
        return counts[c - 'a'];
    }

    void displayFrequency() const {
        cout << "frequency     : ";
        if (isEmpty()) { cout << "(empty string)" << endl; return; }
        for (int i = 0; i < ALPHABET; i++) {
            if (!counts[i]) continue;
            cout << (char)('a' + i) << "=" << counts[i] << " ";
        }
        cout << endl;
    }
};

int main() {
    StringLab lab("Madam Arora teaches malayalam");

    cout << "text          : " << "Madam Arora teaches malayalam" << endl;
    cout << "reversed      : " << lab.reverse() << endl;
    cout << "length        : " << lab.length() << endl;
    cout << "words         : " << lab.wordCount() << endl;
    cout << "vowels        : " << lab.vowelCount() << endl;
    cout << "consonants    : " << lab.consonantCount() << endl;
    cout << "palindrome    : " << (lab.isPalindrome() ? "yes" : "no") << endl;

    StringLab word("madam");
    cout << "madam palindrome : " << (word.isPalindrome() ? "yes" : "no") << endl;

    lab.displayFrequency();
    cout << "count 'a'     : " << lab.countPattern("a") << endl;
    cout << "count 'am'    : " << lab.countPattern("am") << endl;
    cout << "letter 'a'    : " << lab.frequency('a') << endl;
    lab.frequency('1');                       // guarded

    StringLab blank("");
    blank.isPalindrome();
    blank.displayFrequency();

    system("pause");
    return 0;
}
