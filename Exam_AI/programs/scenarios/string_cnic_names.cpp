// SCENARIO: names and a CNIC typed into a form
// The lab asks for string work without library shortcuts: reverse a name,
// check a palindrome, count vowels and count a pattern.
#include <iostream>
#include <string>
using namespace std;

string reverseName(const string& name) {
    string result = name;
    int left = 0, right = (int)result.size() - 1;
    while (left < right) { char hold = result[left]; result[left++] = result[right]; result[right--] = hold; }
    return result;
}

bool isPalindrome(const string& text) {
    int left = 0, right = (int)text.size() - 1;
    while (left < right) {
        char a = text[left], b = text[right];
        if (a >= 'A' && a <= 'Z') a = (char)(a + 32);
        if (b >= 'A' && b <= 'Z') b = (char)(b + 32);
        if (a != b) return false;
        left++; right--;
    }
    return true;
}

int countVowels(const string& text) {
    int total = 0;
    for (int i = 0; i < (int)text.size(); i++) {
        char c = text[i];
        if (c >= 'A' && c <= 'Z') c = (char)(c + 32);
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') total++;
    }
    return total;
}

int countPattern(const string& text, const string& pattern) {
    int total = 0;
    for (int start = 0; start + (int)pattern.size() <= (int)text.size(); start++) {
        bool matched = true;
        for (int k = 0; k < (int)pattern.size(); k++)
            if (text[start + k] != pattern[k]) { matched = false; break; }
        if (matched) total++;
    }
    return total;
}

int main() {
    string name = "Ayesha";
    cout << "name            : " << name << endl;
    cout << "reversed        : " << reverseName(name) << endl;
    cout << "vowels in name  : " << countVowels(name) << endl;

    string candidate = "madam";
    cout << candidate << " palindrome : " << (isPalindrome(candidate) ? "yes" : "no") << endl;
    cout << "hello palindrome: " << (isPalindrome("hello") ? "yes" : "no") << endl;

    string cnic = "35202-1234567-1";
    cout << "cnic            : " << cnic << endl;
    cout << "dashes in cnic  : " << countPattern(cnic, "-") << endl;

    system("pause");
    return 0;
}
