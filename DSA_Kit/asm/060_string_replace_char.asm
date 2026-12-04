; KEYWORDS: replace character string change letter
; Task   : Every 'A' in the string replaced by 'X'
; Build  : nasm -f bin 060_string_replace_char.asm -o 060_string_replace_char.com
; Run    : 060_string_replace_char.com
[org 0x100]
jmp start

msg: db 'CANADA AUSTRALIA', 0

start:
    mov si, msg
next_char:
    mov al, [si]
    cmp al, 0
    je done
    cmp al, 'A'
    jne skip
    mov byte [si], 'X'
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
