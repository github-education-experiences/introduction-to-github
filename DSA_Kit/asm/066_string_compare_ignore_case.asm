; KEYWORDS: compare strings ignore case uppercase cmpsb
; Task   : Compare two strings ignoring case
; Build  : nasm -f bin 066_string_compare_ignore_case.asm -o 066_string_compare_ignore_case.com
; Run    : 066_string_compare_ignore_case.com
[org 0x100]
jmp start

one:  db 'Assembly', 0
two:  db 'ASSEMBLY', 0
same: db 'Same word (case ignored)$'
diff: db 'Different words$'

start:
    mov si, one
    mov di, two
compare:
    mov al, [si]
    mov bl, [di]
    and al, 0xDF                 ; both to upper case
    and bl, 0xDF
    cmp al, bl
    jne different
    cmp al, 0
    je equal
    inc si
    inc di
    jmp compare
equal:
    mov dx, same
    jmp print
different:
    mov dx, diff
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
