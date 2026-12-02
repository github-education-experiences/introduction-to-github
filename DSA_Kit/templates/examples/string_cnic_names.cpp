// SCENARIO: names and a CNIC typed into an admission form
// The lab asks for string work without library shortcuts: reverse a name,
// check a palindrome, count vowels and count a pattern.
#include <iostream>
#include <string>
using namespace std;

class FormCheck {
private:
    string text;

    char lower(char c) const { return (c >= 'A' && c <= 'Z') ? (char)(c + 32) : c; }

public:
    FormCheck(const string& value) { text = value; }

    bool isEmpty() const { return text.empty(); }

    void setText(const string& value) { text = value; }

    string reverseText() const {
        string result = text;
        int left = 0, right = (int)result.size() - 1;
        while (left < right) {
            char hold = result[left]; result[left++] = result[right]; result[right--] = hold;
        }
        return result;
    }

    bool isPalindrome() const {
        if (isEmpty()) { cout << "empty entry : nothing to check" << endl; return false; }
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

    void report(char letter) const {
        int total = 0;
        for (int i = 0; i < (int)text.size(); i++) if (lower(text[i]) == lower(letter)) total++;
        if (total == 0) cout << "'" << letter << "' : not found in the entry" << endl;
        else cout << "'" << letter << "' appears " << total << " time(s)" << endl;
    }
};

int main() {
    FormCheck name("Ayesha");
    cout << "name            : Ayesha" << endl;
    cout << "reversed        : " << name.reverseText() << endl;
    cout << "vowels in name  : " << name.vowelCount() << endl;
    name.report('z');                       // not found
    name.report('a');

    FormCheck candidate("madam");
    cout << "madam palindrome : " << (candidate.isPalindrome() ? "yes" : "no") << endl;

    FormCheck hello("hello");
    cout << "hello palindrome : " << (hello.isPalindrome() ? "yes" : "no") << endl;

    FormCheck cnic("35202-1234567-1");
    cout << "dashes in cnic  : " << cnic.countPattern("-") << endl;

    FormCheck blank("");
    blank.isPalindrome();
    cout << "blank reversed  : '" << blank.reverseText() << "'" << endl;

    system("pause");
    return 0;
}
