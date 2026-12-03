; KEYWORDS: multiply shift add product without mul times
; Task   : Multiplication done by shift and add
; Build  : nasm -f bin 068_numbers_multiply.asm -o 068_numbers_multiply.com
; Run    : 068_numbers_multiply.com
[org 0x100]
jmp start

a:    dw 12
b:    dw 11
text: db 'Product = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [a]
    mov bx, [b]
    xor dx, dx                   ; DX = running total
multiply:
    test bx, 1                   ; lowest bit set?
    jz skip_add
    add dx, ax
skip_add:
    shl ax, 1                    ; AX = AX * 2
    shr bx, 1                    ; move to the next bit of BX
    jnz multiply
    mov ax, dx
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
