; KEYWORDS: palindrome string reverse compare check
; Task   : Check whether a word reads the same backwards
; Build  : nasm -f bin 059_string_palindrome.asm -o 059_string_palindrome.com
; Run    : 059_string_palindrome.com
[org 0x100]
jmp start

text: db 'MADAM', 0
yes:  db 'It is a palindrome$'
no:   db 'It is not a palindrome$' 

start:
    mov si, text
    xor cx, cx
find_end:
    cmp byte [si], 0
    je have_end
    inc si
    inc cx
    jmp find_end
have_end:
    dec si                       ; SI = last character
    mov di, text                 ; DI = first character
check:
    cmp di, si
    jae equal
    mov al, [di]
    cmp al, [si]
    jne different
    inc di
    dec si
    jmp check
equal:
    mov dx, yes
    jmp print
different:
    mov dx, no
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
