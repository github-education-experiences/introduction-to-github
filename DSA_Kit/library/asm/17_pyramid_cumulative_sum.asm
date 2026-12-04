; KEYWORDS: number pyramid cumulative sum nested loops 8086 assembly dosbox size s 506
; Program : number pyramid of size s = 11. Row k contains 1..k..1, so a row sums
;           to k*k; the program adds every row and prints the cumulative sum.
;           Expected total for s = 11 is 506.
; Build   : nasm -f bin pyramid_sum.asm -o pyramid.com
; Run     : DOSBox -> pyramid.com
; Expected output:
;   row  1 sum   1  cumulative   1
;   row  2 sum   4  cumulative   5
;   ...
;   Cumulative sum for s = 11 : 506

org 100h

section .data
rowmsg      db "row ", "$"
summsg      db " sum ", "$"
cummsg      db "  cumulative ", "$"
finalmsg    db 13, 10, "Cumulative sum for s = 11 : $"
newline     db 13, 10, "$"
size        dw 11

section .text
start:
    mov cx, 1               ; current row number k
    xor bx, bx              ; cumulative sum
row_loop:
    cmp cx, [size]
    ja rows_done

    ; row sum = k * k
    mov ax, cx
    mul cx
    mov [rowSum], ax

    add bx, ax
    mov [cumulative], bx

    push cx
    push bx
    mov ax, cx
    call print_number
    mov ah, 09h
    mov dx, summsg
    int 21h
    mov ax, [rowSum]
    call print_number
    mov ah, 09h
    mov dx, cummsg
    int 21h
    mov ax, [cumulative]
    call print_number
    mov ah, 09h
    mov dx, newline
    int 21h
    pop bx
    pop cx

    inc cx
    jmp row_loop

rows_done:
    mov [total], bx

    mov ah, 09h
    mov dx, finalmsg
    int 21h
    mov ax, [total]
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

section .bss
rowSum      resw 1
cumulative  resw 1
total       resw 1
