; KEYWORDS: stack reverse array push pop words
; Task   : Array reversed by pushing it through the stack
; Build  : nasm -f bin 084_stack_reverse_array.asm -o 084_stack_reverse_array.com
; Run    : 084_stack_reverse_array.com
[org 0x100]
jmp start

data:  dw 1, 2, 3, 4, 5
count: dw 5

start:
    mov si, data
    mov cx, [count]
push_loop:
    push word [si]
    add si, 2
    loop push_loop
    mov si, data
    mov cx, [count]
pop_loop:
    pop ax
    mov [si], ax
    add si, 2
    loop pop_loop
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
