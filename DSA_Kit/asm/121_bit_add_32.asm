; KEYWORDS: 32bit addition adc extended precision add
; Task   : Two 32-bit numbers added with ADC
; Build  : nasm -f bin 121_bit_add_32.asm -o 121_bit_add_32.com
; Run    : 121_bit_add_32.com
[org 0x100]
jmp start

a_lo: dw 0x5678
a_hi: dw 0x1234
b_lo: dw 0xFFFF
b_hi: dw 0x0000
r_lo: dw 0
r_hi: dw 0
text: db 'Sum = $'
colon: db ':$'

start:
    mov ax, [a_lo]
    add ax, [b_lo]              ; low halves first
    mov [r_lo], ax
    mov ax, [a_hi]
    adc ax, [b_hi]              ; carry from the low halves
    mov [r_hi], ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [r_hi]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r_lo]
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
