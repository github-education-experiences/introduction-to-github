; KEYWORDS: factorial recursive procedure 8086 assembly dosbox stack multiplication recursion
; Program : factorial of a number using a recursive procedure.
; Build   : nasm -f bin factorial.asm -o fact.com
; Run     : DOSBox -> fact.com
; Expected output:
;   Factorial of 5 = 120

org 100h

section .data
message     db "Factorial of 5 = $"
newline     db 13, 10, "$"

section .text
start:
    mov ah, 09h
    mov dx, message
    int 21h

    mov ax, 5
    call factorial
    call print_number

    mov ah, 09h
    mov dx, newline
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

; factorial : input AX, output AX = AX!
factorial:
    cmp ax, 1
    jbe .base
    push ax
    dec ax
    call factorial
    pop bx
    mul bx
    ret
.base:
    mov ax, 1
    ret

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
