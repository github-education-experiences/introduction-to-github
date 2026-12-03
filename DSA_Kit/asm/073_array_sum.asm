; KEYWORDS: array sum total elements loop
; Task   : Sum of all the numbers in an array
; Build  : nasm -f bin 073_array_sum.asm -o 073_array_sum.com
; Run    : 073_array_sum.com
[org 0x100]
jmp start

data: dw 10, 25, 7, 88, 42, 3
count: dw 6
text: db 'Sum = $'

start:
    mov si, data
    mov cx, [count]
    xor ax, ax
add_loop:
    add ax, [si]
    add si, 2
    loop add_loop
    push ax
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
