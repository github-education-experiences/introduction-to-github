// KEYWORDS: string operations reverse words vowels consonants palindrome substring frequency count characters uppercase lowercase length
#include <iostream>
#include <string>

int stringLength(const std::string& text) {
    int count = 0;
    while (text[count] != '\0') {
        count++;
    }
    return count;
}

std::string reverseString(const std::string& text) {
    std::string result = "";
    for (int i = (int)text.length() - 1; i >= 0; i--) {
        result += text[i];
    }
    return result;
}

bool isPalindrome(const std::string& text) {
    int left = 0;
    int right = (int)text.length() - 1;
    while (left < right) {
        if (text[left] != text[right]) {
            return false;
        }
        left++;
        right--;
    }
    return true;
}

int countVowels(const std::string& text) {
    int total = 0;
    for (int i = 0; i < (int)text.length(); i++) {
        char ch = text[i];
        if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u' ||
            ch == 'A' || ch == 'E' || ch == 'I' || ch == 'O' || ch == 'U') {
            total++;
        }
    }
    return total;
}

std::string toUpperCase(const std::string& text) {
    std::string result = text;
    for (int i = 0; i < (int)result.length(); i++) {
        if (result[i] >= 'a' && result[i] <= 'z') {
            result[i] = result[i] - 32;
        }
    }
    return result;
}

std::string toLowerCase(const std::string& text) {
    std::string result = text;
    for (int i = 0; i < (int)result.length(); i++) {
        if (result[i] >= 'A' && result[i] <= 'Z') {
            result[i] = result[i] + 32;
        }
    }
    return result;
}

int characterFrequency(const std::string& text, char target) {
    int total = 0;
    for (int i = 0; i < (int)text.length(); i++) {
        if (text[i] == target) {
            total++;
        }
    }
    return total;
}

int wordCount(const std::string& text) {
    int words = 0;
    bool insideWord = false;
    for (int i = 0; i < (int)text.length(); i++) {
        if (text[i] == ' ') {
            if (insideWord) {
                words++;
                insideWord = false;
            }
        } else {
            insideWord = true;
        }
    }
    if (insideWord) {
        words++;
    }
    return words;
}

std::string reverseWords(const std::string& text) {
    std::string words[50];
    int wordIndex = 0;
    std::string current = "";
    for (int i = 0; i < (int)text.length(); i++) {
        if (text[i] == ' ') {
            if (current != "") {
                words[wordIndex] = current;
                wordIndex++;
                current = "";
            }
        } else {
            current += text[i];
        }
    }
    if (current != "" && wordIndex < 50) {
        words[wordIndex] = current;
        wordIndex++;
    }
    std::string result = "";
    for (int i = wordIndex - 1; i >= 0; i--) {
        result += words[i];
        if (i > 0) {
            result += " ";
        }
    }
    return result;
}

int main() {
    std::string text = "Data Structures and Algorithms";
    std::cout << "Text          : " << text << std::endl;
    std::cout << "Length        : " << stringLength(text) << std::endl;
    std::cout << "Reversed      : " << reverseString(text) << std::endl;
    std::cout << "Words reversed: " << reverseWords(text) << std::endl;
    std::cout << "Word count    : " << wordCount(text) << std::endl;
    std::cout << "Vowels        : " << countVowels(text) << std::endl;
    std::cout << "Upper case    : " << toUpperCase(text) << std::endl;
    std::cout << "Lower case    : " << toLowerCase(text) << std::endl;
    std::cout << "Count of 'a'  : " << characterFrequency(text, 'a') << std::endl;

    std::string word = "madam";
    std::cout << word << " palindrome? " << (isPalindrome(word) ? "YES" : "NO") << std::endl;
    std::string other = "exam";
    std::cout << other << " palindrome? " << (isPalindrome(other) ? "YES" : "NO") << std::endl;

    system("pause");
    return 0;
}
