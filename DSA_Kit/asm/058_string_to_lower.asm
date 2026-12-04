; KEYWORDS: lowercase convert string upper to lower ascii
; Task   : Whole string converted to small letters
; Build  : nasm -f bin 058_string_to_lower.asm -o 058_string_to_lower.com
; Run    : 058_string_to_lower.com
[org 0x100]
jmp start

msg: db 'ASSEMBLY LANGUAGE', 0

start:
    mov si, msg
next_char:
    mov al, [si]
    cmp al, 0
    je done
    cmp al, 'A'
    jb skip
    cmp al, 'Z'
    ja skip
    add byte [si], 32            ; A..Z becomes a..z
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
