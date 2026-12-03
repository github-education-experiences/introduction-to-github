; KEYWORDS: multiply two 32bit numbers 64bit answer mul extended
; Task   : Two 32-bit numbers multiplied into a 64-bit answer
; Build  : nasm -f bin 105_bit_multiply_32x32.asm -o 105_bit_multiply_32x32.com
; Run    : 105_bit_multiply_32x32.com
[org 0x100]
jmp start

a_lo: dw 0x1234
a_hi: dw 0x0000
b_lo: dw 0x5678
b_hi: dw 0x0000
r0:   dw 0
r1:   dw 0
r2:   dw 0
r3:   dw 0
text: db 'Product = $'
colon: db ':$'

start:
    mov ax, [a_lo]              ; a_lo * b_lo
    mul word [b_lo]
    mov [r0], ax
    mov [r1], dx

    mov ax, [a_lo]              ; a_lo * b_hi
    mul word [b_hi]
    add [r1], ax
    adc dx, 0
    mov [r2], dx
    mov word [r3], 0

    mov ax, [a_hi]              ; a_hi * b_lo
    mul word [b_lo]
    add [r1], ax
    adc [r2], dx
    adc word [r3], 0

    mov ax, [a_hi]              ; a_hi * b_hi
    mul word [b_hi]
    add [r2], ax
    adc [r3], dx

    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [r3]                ; the 64-bit answer, highest word first
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r2]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r1]
    call print_hex
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov ax, [r0]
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
