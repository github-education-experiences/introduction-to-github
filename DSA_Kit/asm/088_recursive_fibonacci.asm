; KEYWORDS: recursive fibonacci subroutine recursion two calls
; Task   : Fibonacci number computed recursively
; Build  : nasm -f bin 088_recursive_fibonacci.asm -o 088_recursive_fibonacci.com
; Run    : 088_recursive_fibonacci.com
[org 0x100]
jmp start

n:    dw 10
text: db 'Fibonacci = $'

start:
    mov ax, [n]
    call fib                      ; AX = fib(n)
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

fib:                             ; AX = n, returns AX = fib(n)
    cmp ax, 2
    jb fib_base
    push ax
    dec ax
    call fib                      ; AX = fib(n-1)
    mov bx, ax
    pop ax
    push bx
    sub ax, 2
    call fib                      ; AX = fib(n-2)
    pop bx
    add ax, bx
    ret
fib_base:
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
