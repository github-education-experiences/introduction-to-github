; KEYWORDS: stack push pop lifo demonstration order
; Task   : Stack used to reverse three pushes
; Build  : nasm -f bin 083_stack_push_pop.asm -o 083_stack_push_pop.com
; Run    : 083_stack_push_pop.com
[org 0x100]
jmp start

one: db '1$'
two: db '2$'
three: db '3$'

start:
    push word [slot1]
    push word [slot2]
    push word [slot3]
    pop ax                       ; last in, first out
    mov dx, one
    call show_pair
    pop ax
    mov dx, two
    call show_pair
    pop ax
    mov dx, three
    call show_pair
    mov ax, 0x4C00
    int 0x21

show_pair:                       ; DX = message, AX = value
    push ax
    mov ah, 0x09
    int 0x21
    pop ax
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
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

slot1: dw 11
slot2: dw 22
slot3: dw 33
