; KEYWORDS: reverse bits byte mirror shift carry
; Task   : The bits of a byte in reverse order
; Build  : nasm -f bin 113_bit_reverse_byte.asm -o 113_bit_reverse_byte.com
; Run    : 113_bit_reverse_byte.com
[org 0x100]
jmp start

value: dw 0x00B4
text:  db 'Reversed = $'

start:
    mov ax, [value]
    xor bx, bx
    mov cx, 8
reverse:
    shl bx, 1                   ; make room for the next bit
    shr ax, 1                   ; take the lowest bit into the carry
    adc bx, 0
    loop reverse
    push bx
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
