// KEYWORDS: string matching kmp knuth morris pratt naive pattern search anagram frequency character count substring
#include <iostream>
#include <string>

void buildFailureTable(const std::string& pattern, int failure[]) {
    int length = (int)pattern.length();
    failure[0] = 0;
    int matched = 0;
    for (int i = 1; i < length; i++) {
        while (matched > 0 && pattern[i] != pattern[matched]) {
            matched = failure[matched - 1];
        }
        if (pattern[i] == pattern[matched]) {
            matched++;
        }
        failure[i] = matched;
    }
}

int naiveSearch(const std::string& text, const std::string& pattern, int& comparisons) {
    int textLength = (int)text.length();
    int patternLength = (int)pattern.length();
    comparisons = 0;
    if (patternLength == 0 || patternLength > textLength) {
        return -1;
    }
    for (int i = 0; i <= textLength - patternLength; i++) {
        int j = 0;
        while (j < patternLength) {
            comparisons++;
            if (text[i + j] != pattern[j]) {
                break;
            }
            j++;
        }
        if (j == patternLength) {
            return i;
        }
    }
    return -1;
}

int kmpSearch(const std::string& text, const std::string& pattern,
              int& comparisons) {
    int textLength = (int)text.length();
    int patternLength = (int)pattern.length();
    comparisons = 0;
    if (patternLength == 0 || patternLength > textLength) {
        return -1;
    }
    int failure[100];
    buildFailureTable(pattern, failure);
    int matched = 0;
    for (int i = 0; i < textLength; i++) {
        while (matched > 0) {
            comparisons++;
            if (text[i] == pattern[matched]) {
                break;
            }
            matched = failure[matched - 1];
        }
        if (text[i] == pattern[matched]) {
            comparisons++;
            matched++;
        }
        if (matched == patternLength) {
            return i - patternLength + 1;
        }
    }
    return -1;
}

void countAllMatches(const std::string& text, const std::string& pattern) {
    int textLength = (int)text.length();
    int patternLength = (int)pattern.length();
    int total = 0;
    for (int i = 0; i <= textLength - patternLength; i++) {
        bool same = true;
        for (int j = 0; j < patternLength; j++) {
            if (text[i + j] != pattern[j]) {
                same = false;
                break;
            }
        }
        if (same) {
            total++;
            std::cout << "  match at index " << i << std::endl;
        }
    }
    std::cout << "  total matches: " << total << std::endl;
}

bool isAnagram(const std::string& first, const std::string& second) {
    if (first.length() != second.length()) {
        return false;
    }
    int counts[256];
    for (int i = 0; i < 256; i++) {
        counts[i] = 0;
    }
    for (int i = 0; i < (int)first.length(); i++) {
        counts[(unsigned char)first[i]]++;
        counts[(unsigned char)second[i]]--;
    }
    for (int i = 0; i < 256; i++) {
        if (counts[i] != 0) {
            return false;
        }
    }
    return true;
}

void characterFrequency(const std::string& text) {
    int counts[256];
    for (int i = 0; i < 256; i++) {
        counts[i] = 0;
    }
    for (int i = 0; i < (int)text.length(); i++) {
        counts[(unsigned char)text[i]]++;
    }
    std::cout << "Character frequency:" << std::endl;
    for (int i = 0; i < 256; i++) {
        if (counts[i] > 0) {
            std::cout << "  '" << (char)i << "' : " << counts[i] << std::endl;
        }
    }
}

std::string toUpperCase(const std::string& text) {
    std::string result = text;
    for (int i = 0; i < (int)result.length(); i++) {
        if (result[i] >= 'a' && result[i] <= 'z') {
            result[i] = (char)(result[i] - 32);
        }
    }
    return result;
}

int main() {
    std::string text = "ABABDABACDABABCABAB";
    std::string pattern = "ABABCABAB";

    std::cout << "Text    : " << text << std::endl;
    std::cout << "Pattern : " << pattern << std::endl;

    int comparisons = 0;
    int index = naiveSearch(text, pattern, comparisons);
    std::cout << "Naive search : index " << index
              << "  comparisons " << comparisons << std::endl;

    index = kmpSearch(text, pattern, comparisons);
    std::cout << "KMP search   : index " << index
              << "  comparisons " << comparisons << std::endl;

    std::cout << "All matches of 'ABA':" << std::endl;
    countAllMatches(text, "ABA");

    int failure[100];
    buildFailureTable(pattern, failure);
    std::cout << "KMP failure table for " << pattern << ": ";
    for (int i = 0; i < (int)pattern.length(); i++) {
        std::cout << failure[i] << " ";
    }
    std::cout << std::endl;

    std::cout << std::endl;
    std::cout << "listen / silent anagram : "
              << (isAnagram("listen", "silent") ? "yes" : "no") << std::endl;
    std::cout << "hello / world anagram   : "
              << (isAnagram("hello", "world") ? "yes" : "no") << std::endl;
    std::cout << "Uppercase of 'data structures': "
              << toUpperCase("data structures") << std::endl;

    std::cout << std::endl;
    characterFrequency("banana");

    system("pause");
    return 0;
}
