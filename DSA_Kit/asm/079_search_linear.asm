; KEYWORDS: linear search find number array sequential
; Task   : Linear search for a number in an array
; Build  : nasm -f bin 079_search_linear.asm -o 079_search_linear.com
; Run    : 079_search_linear.com
[org 0x100]
jmp start

data:  dw 10, 25, 7, 88, 42, 3
count: dw 6
want:  dw 88
found: db 'Found at index $'
lost:  db 'Not found$'

start:
    mov si, data
    mov cx, [count]
    xor bx, bx                   ; BX = index
next:
    mov ax, [si]
    cmp ax, [want]
    je hit
    add si, 2
    inc bx
    loop next
    mov ah, 0x09
    mov dx, lost
    int 0x21
    jmp done
hit:
    push bx
    mov ah, 0x09
    mov dx, found
    int 0x21
    pop ax
    call print_num
done:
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
