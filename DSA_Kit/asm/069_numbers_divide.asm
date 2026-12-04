; KEYWORDS: divide division quotient remainder div
; Task   : Division with quotient and remainder printed
; Build  : nasm -f bin 069_numbers_divide.asm -o 069_numbers_divide.com
; Run    : 069_numbers_divide.com
[org 0x100]
jmp start

a:      dw 47
b:      dw 5
qtext:  db 'Quotient  = $'
rtext:  db 13, 10, 'Remainder = $'

start:
    mov ax, [a]
    xor dx, dx
    div word [b]                 ; AX = quotient, DX = remainder
    push dx
    push ax
    mov ah, 0x09
    mov dx, qtext
    int 0x21
    pop ax
    call print_num
    mov ah, 0x09
    mov dx, rtext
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
