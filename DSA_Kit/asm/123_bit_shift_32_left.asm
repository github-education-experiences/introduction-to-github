; KEYWORDS: 32bit shift left shl rcl two words
; Task   : A 32-bit number shifted left by one
; Build  : nasm -f bin 123_bit_shift_32_left.asm -o 123_bit_shift_32_left.com
; Run    : 123_bit_shift_32_left.com
[org 0x100]
jmp start

lo:   dw 0x8000
hi:   dw 0x0001
text: db 'Shifted = $'
colon: db ':$'

start:
    shl word [lo], 1            ; the bit pushed out lands in the carry
    rcl word [hi], 1            ; and is pulled into the high word
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [hi]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [lo]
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
