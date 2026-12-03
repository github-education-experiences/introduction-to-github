; KEYWORDS: fibonacci series sequence loop numbers
; Task   : First ten Fibonacci numbers
; Build  : nasm -f bin 071_numbers_fibonacci.asm -o 071_numbers_fibonacci.com
; Run    : 071_numbers_fibonacci.com
[org 0x100]
jmp start

start:
    mov ax, 0                    ; first number
    mov bx, 1                    ; second number
    mov cx, 10                   ; how many to print
next:
    push ax
    push bx
    push cx
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    pop cx
    pop bx
    pop ax
    mov dx, ax
    add dx, bx                   ; next = previous two added
    mov ax, bx
    mov bx, dx
    loop next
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
