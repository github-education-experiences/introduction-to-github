; KEYWORDS: multiply shift add algorithm without mul
; Task   : Multiplication by shifting and adding
; Build  : nasm -f bin 125_bit_multiply_shift_add.asm -o 125_bit_multiply_shift_add.com
; Run    : 125_bit_multiply_shift_add.com
[org 0x100]
jmp start

a:     dw 13
b:     dw 11
text:  db '13 x 11 = $'

start:
    mov bx, [a]                 ; BX is shifted left every round
    mov cx, [b]                 ; CX holds the multiplier bits
    xor dx, dx                  ; DX collects the product
next_bit:
    test cx, 1
    jz skip_add
    add dx, bx
skip_add:
    shl bx, 1
    shr cx, 1
    jnz next_bit
    push dx
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:                       ; AX = number, prints decimal
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
