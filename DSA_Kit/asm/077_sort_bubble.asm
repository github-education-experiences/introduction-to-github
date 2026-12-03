; KEYWORDS: bubble sort array ascending swap nested loops
; Task   : Bubble sort of a word array, then print it
; Build  : nasm -f bin 077_sort_bubble.asm -o 077_sort_bubble.com
; Run    : 077_sort_bubble.com
[org 0x100]
jmp start

data:  dw 88, 42, 7, 25, 10, 3
count: dw 6

start:
    mov cx, [count]
    dec cx                       ; number of passes
outer:
    push cx
    mov si, data
    mov bx, cx                   ; comparisons this pass
inner:
    mov ax, [si]
    cmp ax, [si + 2]
    jbe no_swap
    xchg ax, [si + 2]            ; swap the pair
    mov [si], ax
no_swap:
    add si, 2
    dec bx
    jnz inner
    pop cx
    loop outer
    mov si, data
    mov cx, [count]
print_loop:
    mov ax, [si]
    push cx
    push si
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    pop si
    pop cx
    add si, 2
    loop print_loop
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
