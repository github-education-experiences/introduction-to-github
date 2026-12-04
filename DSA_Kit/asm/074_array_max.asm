; KEYWORDS: array maximum largest max element
; Task   : Largest number in an array
; Build  : nasm -f bin 074_array_max.asm -o 074_array_max.com
; Run    : 074_array_max.com
[org 0x100]
jmp start

data: dw 10, 25, 7, 88, 42, 3
count: dw 6
text: db 'Maximum = $'

start:
    mov si, data
    mov cx, [count]
    dec cx
    mov ax, [si]                 ; AX = best so far
    add si, 2
compare:
    cmp ax, [si]
    jae keep
    mov ax, [si]
keep:
    add si, 2
    loop compare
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
