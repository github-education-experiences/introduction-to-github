; KEYWORDS: add two numbers sum arithmetic print number
; Task   : Two numbers added and the sum printed
; Build  : nasm -f bin 067_numbers_add.asm -o 067_numbers_add.com
; Run    : 067_numbers_add.com
[org 0x100]
jmp start

a:    dw 1234
b:    dw 4321
text: db 'Sum = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov ax, [a]
    add ax, [b]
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
