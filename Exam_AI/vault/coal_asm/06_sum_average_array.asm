; KEYWORDS: sum average of array 8086 assembly dosbox loop elements word addition division
; Program : sum and average of five 16 bit numbers.
; Build   : nasm -f bin sum_average.asm -o sum_avg.com
; Run     : DOSBox -> sum_avg.com
; Expected output:
;   Sum     = 150
;   Average = 30

org 100h

section .data
numbers     dw 10, 20, 30, 40, 50
count       dw 5
summsg      db "Sum     = $"
avgmsg      db 13, 10, "Average = $"
newline     db 13, 10, "$"

section .text
start:
    mov cx, [count]
    mov si, numbers
    xor ax, ax
    xor bx, bx

add_loop:
    add ax, [si]
    add si, 2
    loop add_loop

    mov [total], ax

    mov ah, 09h
    mov dx, summsg
    int 21h
    mov ax, [total]
    call print_number

    mov ah, 09h
    mov dx, avgmsg
    int 21h
    mov ax, [total]
    xor dx, dx
    mov bx, [count]
    div bx
    call print_number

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
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
print_digit:
    pop dx
    add dl, '0'
    mov ah, 02h
    int 21h
    loop print_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret

section .bss
total resw 1
