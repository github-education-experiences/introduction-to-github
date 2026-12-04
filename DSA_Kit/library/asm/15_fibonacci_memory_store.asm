; KEYWORDS: fibonacci first five numbers store consecutive memory locations array 8086 assembly dosbox
; Program : calculate the first 5 Fibonacci numbers and store them in consecutive
;           memory locations (fibSeries), then print the stored values.
; Build   : nasm -f bin fibonacci_store.asm -o fibstore.com
; Run     : DOSBox -> fibstore.com
; Expected output:
;   Stored values: 0 1 1 2 3

org 100h

section .data
message     db "Stored values: $"
newline     db 13, 10, "$"

section .text
start:
    ; build the series in memory: fibSeries[0]=0, [1]=1, [i]=[i-1]+[i-2]
    mov word [fibSeries], 0
    mov word [fibSeries + 2], 1

    mov cx, 2               ; index of the next value to write
build_loop:
    cmp cx, 5
    jae built

    mov bx, cx
    shl bx, 1               ; byte offset = index * 2
    mov ax, [fibSeries + bx - 4]   ; previous value
    add ax, [fibSeries + bx - 2]   ; value before that
    mov [fibSeries + bx], ax
    inc cx
    jmp build_loop

built:
    mov ah, 09h
    mov dx, message
    int 21h

    mov cx, 5
    mov si, fibSeries
print_loop:
    mov ax, [si]
    call print_number
    mov ah, 02h
    mov dl, ' '
    int 21h
    add si, 2
    loop print_loop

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
fibSeries resw 5
