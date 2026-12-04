; KEYWORDS: fibonacci series 8086 assembly dosbox loop sequence first ten numbers
; Program : print the first ten Fibonacci numbers.
; Build   : nasm -f bin fibonacci.asm -o fib.com
; Run     : DOSBox -> fib.com
; Expected output:
;   Fibonacci: 0 1 1 2 3 5 8 13 21 34

org 100h

section .data
message     db "Fibonacci: $"
newline     db 13, 10, "$"

section .text
start:
    mov ah, 09h
    mov dx, message
    int 21h

    mov cx, 10
    xor ax, ax
    mov bx, 1

series_loop:
    push cx
    push bx
    call print_number
    mov ah, 02h
    mov dl, ' '
    int 21h
    pop bx
    pop cx
    add ax, bx
    xchg ax, bx
    loop series_loop

    mov ah, 09h
    mov dx, newline
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

print_number:
    push ax
    push bx
    push cx
    push dx
    mov cx, 0
    mov bx, 10
.divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz .divide
.print:
    pop dx
    add dl, '0'
    mov ah, 02h
    int 21h
    loop .print
    pop dx
    pop cx
    pop bx
    pop ax
    ret
