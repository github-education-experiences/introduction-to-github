; KEYWORDS: selection sort array 8086 assembly dosbox ascending order nested loops swap words
; Program : sort ten bytes in ascending order using selection sort and print them.
; Build   : nasm -f bin selection_sort.asm -o selsort.com
; Run     : DOSBox -> selsort.com
; Expected output:
;   Before: 9 3 7 1 8 2 6 4 5 0
;   After : 0 1 2 3 4 5 6 7 8 9

org 100h

section .data
numbers     db 9, 3, 7, 1, 8, 2, 6, 4, 5, 0
count       dw 10
beforemsg   db "Before: $"
aftermsg    db 13, 10, "After : $"
newline     db 13, 10, "$"

section .text
start:
    mov ah, 09h
    mov dx, beforemsg
    int 21h
    call print_array

    call selection_sort

    mov ah, 09h
    mov dx, aftermsg
    int 21h
    call print_array

    mov ah, 09h
    mov dx, newline
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

selection_sort:
    push ax
    push bx
    push cx
    push dx
    push si
    push di

    mov cx, 0
outer:
    cmp cx, 9
    jae outer_done
    mov di, cx
    mov dx, cx
    inc dx
inner:
    cmp dx, 10
    jae inner_done
    mov al, [numbers + di]
    cmp [numbers + dx], al
    jae no_change
    mov di, dx
no_change:
    inc dx
    jmp inner
inner_done:
    cmp di, cx
    je no_swap
    mov al, [numbers + cx]
    mov bl, [numbers + di]
    mov [numbers + cx], bl
    mov [numbers + di], al
no_swap:
    inc cx
    jmp outer
outer_done:
    pop di
    pop si
    pop dx
    pop cx
    pop bx
    pop ax
    ret

print_array:
    push ax
    push bx
    push cx
    push dx
    push si
    mov cx, 10
    mov si, 0
print_loop:
    mov al, [numbers + si]
    xor ah, ah
    call print_number
    mov ah, 02h
    mov dl, ' '
    int 21h
    inc si
    loop print_loop
    pop si
    pop dx
    pop cx
    pop bx
    pop ax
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
