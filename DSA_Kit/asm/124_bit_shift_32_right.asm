; KEYWORDS: 32bit shift right shr rcr two words divide by two
; Task   : A 32-bit number shifted right by one
; Build  : nasm -f bin 124_bit_shift_32_right.asm -o 124_bit_shift_32_right.com
; Run    : 124_bit_shift_32_right.com
[org 0x100]
jmp start

lo:   dw 0x0000
hi:   dw 0x0003
text: db 'Shifted = $'
colon: db ':$'

start:
    shr word [hi], 1            ; the bit pushed out lands in the carry
    rcr word [lo], 1            ; and is pulled into the low word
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
