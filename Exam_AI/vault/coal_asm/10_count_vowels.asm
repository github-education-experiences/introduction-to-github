; KEYWORDS: count vowels consonants string 8086 assembly dosbox character compare length
; Program : count vowels and consonants in a string.
; Build   : nasm -f bin count_vowels.asm -o vowels.com
; Run     : DOSBox -> vowels.com
; Expected output:
;   String    : COMPUTER SCIENCE
;   Vowels    : 6
;   Consonants: 9

org 100h

section .data
text        db "COMPUTER SCIENCE", "$"
stringmsg   db "String    : $"
vowelmsg    db 13, 10, "Vowels    : $"
consmsg     db 13, 10, "Consonants: $"
newline     db 13, 10, "$"

section .text
start:
    mov ah, 09h
    mov dx, stringmsg
    int 21h
    mov ah, 09h
    mov dx, text
    int 21h

    mov si, text
    xor cx, cx
    xor bx, bx

scan_loop:
    mov al, [si]
    cmp al, '$'
    je scan_done
    cmp al, ' '
    je next_char
    cmp al, 'A'
    jb check_lower
    cmp al, 'Z'
    ja check_lower
    jmp count_letter
check_lower:
    cmp al, 'a'
    jb next_char
    cmp al, 'z'
    ja next_char
count_letter:
    cmp al, 'A'
    je vowel
    cmp al, 'E'
    je vowel
    cmp al, 'I'
    je vowel
    cmp al, 'O'
    je vowel
    cmp al, 'U'
    je vowel
    cmp al, 'a'
    je vowel
    cmp al, 'e'
    je vowel
    cmp al, 'i'
    je vowel
    cmp al, 'o'
    je vowel
    cmp al, 'u'
    je vowel
    inc bx
    jmp next_char
vowel:
    inc cx
next_char:
    inc si
    jmp scan_loop
scan_done:
    mov [vowels], cx
    mov [consonants], bx

    mov ah, 09h
    mov dx, vowelmsg
    int 21h
    mov ax, [vowels]
    call print_number

    mov ah, 09h
    mov dx, consmsg
    int 21h
    mov ax, [consonants]
    call print_number

    mov ah, 09h
    mov dx, newline
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

print_number:
    push ax
    push bx
    push cx
    push dx
    mov cx, 0
    mov bx, 10
.divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz .divide
.print:
    pop dx
    add dl, '0'
    mov ah, 02h
    int 21h
    loop .print
    pop dx
    pop cx
    pop bx
    pop ax
    ret

section .bss
vowels resw 1
consonants resw 1
