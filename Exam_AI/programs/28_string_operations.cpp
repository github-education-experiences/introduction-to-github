// TEMPLATE: string operations without library shortcuts
// Keywords: string, reverse, palindrome, vowels, frequency, count words, pattern matching
// No scenario: each operation is its own function and main() tests them all.
#include <iostream>
#include <string>
using namespace std;

string reverseText(const string& text) {
    string result = text;
    int left = 0, right = (int)result.size() - 1;
    while (left < right) { char hold = result[left]; result[left++] = result[right]; result[right--] = hold; }
    return result;
}

bool isPalindrome(const string& text) {
    int left = 0, right = (int)text.size() - 1;
    while (left < right) {
        while (left < right && text[left] == ' ') left++;
        while (left < right && text[right] == ' ') right--;
        char a = text[left], b = text[right];
        if (a >= 'A' && a <= 'Z') a = (char)(a + 32);
        if (b >= 'A' && b <= 'Z') b = (char)(b + 32);
        if (a != b) return false;
        left++; right--;
    }
    return true;
}

void countVowelsConsonants(const string& text, int& vowels, int& consonants) {
    vowels = consonants = 0;
    for (int i = 0; i < (int)text.size(); i++) {
        char c = text[i];
        if (c >= 'A' && c <= 'Z') c = (char)(c + 32);
        if (c < 'a' || c > 'z') continue;
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') vowels++;
        else consonants++;
    }
}

string letterFrequency(const string& text) {
    int counts[26] = {0};
    for (int i = 0; i < (int)text.size(); i++) {
        char c = text[i];
        if (c >= 'A' && c <= 'Z') c = (char)(c + 32);
        if (c >= 'a' && c <= 'z') counts[c - 'a']++;
    }
    string result;
    for (int i = 0; i < 26; i++) {
        if (!counts[i]) continue;
        result += (char)('a' + i);
        result += "=";
        result += (char)('0' + counts[i] % 10);
        result += " ";
    }
    return result;
}

int countWords(const string& text) {
    int total = 0;
    bool inside = false;
    for (int i = 0; i < (int)text.size(); i++) {
        if (text[i] == ' ' || text[i] == '\t') inside = false;
        else if (!inside) { inside = true; total++; }
    }
    return total;
}

int countPattern(const string& text, const string& pattern) {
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

int main() {
    string text = "Madam Arora teaches malayalam";
    cout << "text          : " << text << endl;
    cout << "reversed      : " << reverseText(text) << endl;
    cout << "words         : " << countWords(text) << endl;
    cout << "palindrome    : " << (isPalindrome(text) ? "yes" : "no") << endl;
    cout << "palindrome madam: " << (isPalindrome("madam") ? "yes" : "no") << endl;

    int vowels = 0, consonants = 0;
    countVowelsConsonants(text, vowels, consonants);
    cout << "vowels        : " << vowels << endl;
    cout << "consonants    : " << consonants << endl;
    cout << "frequency     : " << letterFrequency(text) << endl;
    cout << "count 'a'     : " << countPattern(text, "a") << endl;
    cout << "count 'am'    : " << countPattern(text, "am") << endl;
    system("pause");
    return 0;
}
