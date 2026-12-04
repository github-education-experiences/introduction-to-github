; KEYWORDS: swap every pair of bits bit pairs ax nibble
; Task   : Swap every pair of bits in AX
; Build  : nasm -f bin 101_bit_swap_pairs.asm -o 101_bit_swap_pairs.com
; Run    : 101_bit_swap_pairs.com
[org 0x100]
jmp start

value: dw 0xB4                  ; 1011 0100
text:  db 'Swapped = $'

start:
    mov ax, [value]
    mov bx, ax
    and bx, 0xAA                ; the odd bits of every pair
    shr bx, 1                   ; move them down
    and ax, 0x55                ; the even bits of every pair
    shl ax, 1                   ; move them up
    or ax, bx                   ; put the pairs back together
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
