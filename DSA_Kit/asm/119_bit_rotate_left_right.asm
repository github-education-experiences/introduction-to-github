; KEYWORDS: rotate left right rol ror bits wrap
; Task   : ROL and ROR moving bits around the ends
; Build  : nasm -f bin 119_bit_rotate_left_right.asm -o 119_bit_rotate_left_right.com
; Run    : 119_bit_rotate_left_right.com
[org 0x100]
jmp start

value: dw 0x8001
ltext: db 'ROL 3 = $'
rtext: db '  ROR 2 = $'

start:
    mov ax, [value]
    rol ax, 3
    push ax
    mov ah, 0x09
    mov dx, ltext
    int 0x21
    pop ax
    call print_hex
    ror ax, 2
    push ax
    mov ah, 0x09
    mov dx, rtext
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
