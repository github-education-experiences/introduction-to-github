; KEYWORDS: parameters stack subroutine push bp calling convention
; Task   : Parameters passed to a subroutine on the stack
; Build  : nasm -f bin 090_subroutine_stack_params.asm -o 090_subroutine_stack_params.com
; Run    : 090_subroutine_stack_params.com
[org 0x100]
jmp start

text: db 'Total = $'

start:
    mov ax, 100
    push ax                       ; first parameter
    mov ax, 250
    push ax                       ; second parameter
    call add_two                  ; reads both from the stack
    add sp, 4                     ; caller removes the parameters
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

add_two:                         ; [bp+4] and [bp+6] are the parameters
    push bp
    mov bp, sp
    mov ax, [bp + 4]
    add ax, [bp + 6]
    pop bp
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
