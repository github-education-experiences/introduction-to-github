; KEYWORDS: array average mean sum divide
; Task   : Average of an array, integer division
; Build  : nasm -f bin 076_array_average.asm -o 076_array_average.com
; Run    : 076_array_average.com
[org 0x100]
jmp start

data:  dw 10, 20, 30, 40, 50
count: dw 5
text:  db 'Average = $'

start:
    mov si, data
    mov cx, [count]
    xor ax, ax
add_loop:
    add ax, [si]
    add si, 2
    loop add_loop
    xor dx, dx
    div word [count]             ; AX = total / count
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
