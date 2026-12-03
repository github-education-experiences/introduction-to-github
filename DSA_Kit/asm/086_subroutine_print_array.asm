; KEYWORDS: subroutine print array loop procedure parameters
; Task   : Subroutine that prints a whole array
; Build  : nasm -f bin 086_subroutine_print_array.asm -o 086_subroutine_print_array.com
; Run    : 086_subroutine_print_array.com
[org 0x100]
jmp start

data:  dw 10, 20, 30, 40, 50
count: dw 5

start:
    mov si, data                 ; SI = address
    mov cx, [count]              ; CX = how many
    call print_array
    mov ax, 0x4C00
    int 0x21

print_array:                     ; SI, CX in, nothing out
    push ax
    push bx
    push cx
    push si
next:
    mov ax, [si]
    call print_num
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    add si, 2
    loop next
    pop si
    pop cx
    pop bx
    pop ax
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
