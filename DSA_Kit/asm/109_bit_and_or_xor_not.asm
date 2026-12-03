; KEYWORDS: and or xor not bitwise logical operations truth table bit manipulation masking
; Task   : AND, OR, XOR and NOT on the same pair of numbers
; Build  : nasm -f bin 109_bit_and_or_xor_not.asm -o 109_bit_and_or_xor_not.com
; Run    : 109_bit_and_or_xor_not.com
[org 0x100]
jmp start

a:     dw 0x0F
b:     dw 0x33
atext: db 'AND OR XOR NOT = $'
gap:   db ' $'

start:
    mov ah, 0x09
    mov dx, atext
    int 0x21

    mov ax, [a]
    and ax, [b]
    call print_hex
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [a]
    or ax, [b]
    call print_hex
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [a]
    xor ax, [b]
    call print_hex
    mov ah, 0x09
    mov dx, gap
    int 0x21

    mov ax, [a]
    not ax
    call print_hex
    mov ax, 0x4C00
    int 0x21

print_hex:                       ; AX printed as four hex digits
    push ax
    push bx
    push cx
    push dx
    mov bx, ax
    mov cx, 4
hex_digit:
    rol bx, 4
    mov dl, bl
    and dl, 0x0F
    add dl, '0'
    cmp dl, '9'
    jbe hex_show
    add dl, 7
hex_show:
    mov ah, 0x02
    int 0x21
    loop hex_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret
