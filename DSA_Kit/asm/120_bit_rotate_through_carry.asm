; KEYWORDS: rotate through carry rcl stc carry flag bit
; Task   : RCL pushing the carry flag into the number
; Build  : nasm -f bin 120_bit_rotate_through_carry.asm -o 120_bit_rotate_through_carry.com
; Run    : 120_bit_rotate_through_carry.com
[org 0x100]
jmp start

text: db 'AX = $'

start:
    xor ax, ax
    stc                         ; carry = 1 (XOR above cleared it)
    rcl ax, 1                   ; the carry becomes bit 0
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
