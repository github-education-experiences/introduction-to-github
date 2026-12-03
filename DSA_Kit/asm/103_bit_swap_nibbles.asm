; KEYWORDS: swap the nibbles in each byte ax rotate
; Task   : Swap the nibbles inside each byte of AX
; Build  : nasm -f bin 103_bit_swap_nibbles.asm -o 103_bit_swap_nibbles.com
; Run    : 103_bit_swap_nibbles.com
[org 0x100]
jmp start

text: db 'AX = $'

start:
    mov ax, 0x1234
    rol ah, 4                   ; 12 -> 21
    rol al, 4                   ; 34 -> 43
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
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
