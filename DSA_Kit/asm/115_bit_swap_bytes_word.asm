; KEYWORDS: swap bytes word high low xchg ah al
; Task   : Bytes of a word exchanged
; Build  : nasm -f bin 115_bit_swap_bytes_word.asm -o 115_bit_swap_bytes_word.com
; Run    : 115_bit_swap_bytes_word.com
[org 0x100]
jmp start

value: dw 0x1234
text:  db 'Swapped = $'

start:
    mov ax, [value]
    xchg ah, al                 ; 12 34 becomes 34 12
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
