; KEYWORDS: uppercase convert string lower to upper ascii
; Task   : Whole string converted to capital letters
; Build  : nasm -f bin 057_string_to_upper.asm -o 057_string_to_upper.com
; Run    : 057_string_to_upper.com
[org 0x100]
jmp start

msg: db 'assembly language', 0

start:
    mov si, msg
next_char:
    mov al, [si]
    cmp al, 0
    je done
    cmp al, 'a'
    jb skip
    cmp al, 'z'
    ja skip
    sub byte [si], 32            ; a..z becomes A..Z
skip:
    inc si
    jmp next_char
done:
    mov byte [si], '$'
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ax, 0x4C00
    int 0x21
