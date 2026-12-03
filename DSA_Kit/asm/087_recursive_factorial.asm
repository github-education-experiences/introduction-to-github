; KEYWORDS: recursive factorial subroutine call stack recursion
; Task   : Factorial computed by a recursive subroutine
; Build  : nasm -f bin 087_recursive_factorial.asm -o 087_recursive_factorial.com
; Run    : 087_recursive_factorial.com
[org 0x100]
jmp start

n:    dw 6
text: db 'Factorial = $'

start:
    mov ax, [n]
    call factorial                ; AX = n!
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

factorial:                       ; AX in, AX = AX!
    cmp ax, 1
    jbe base
    push ax                       ; save n
    dec ax
    call factorial                ; AX = (n-1)!
    pop bx                        ; BX = n
    mul bx                        ; AX = n * (n-1)!
    ret
base:
    mov ax, 1
    ret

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
