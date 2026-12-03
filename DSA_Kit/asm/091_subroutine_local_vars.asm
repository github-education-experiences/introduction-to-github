; KEYWORDS: local variables bp stack frame subroutine
; Task   : Subroutine with its own local variables on the stack
; Build  : nasm -f bin 091_subroutine_local_vars.asm -o 091_subroutine_local_vars.com
; Run    : 091_subroutine_local_vars.com
[org 0x100]
jmp start

text: db 'Square = $'

start:
    mov ax, 12
    push ax
    call square
    add sp, 2
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

square:                          ; one local word, [bp-2]
    push bp
    mov bp, sp
    sub sp, 2                     ; make room for the local
    mov ax, [bp + 4]
    mov [bp - 2], ax              ; local = parameter
    mul word [bp - 2]             ; DX:AX = local * local
    mov sp, bp                    ; throw the local away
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
