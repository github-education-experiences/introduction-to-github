; KEYWORDS: chain interrupts old handler save restore call ivt 21h count
; Task   : Old INT 21h handler saved, counted and chained
; Build  : nasm -f bin 099_interrupt_chain_21h.asm -o 099_interrupt_chain_21h.com
; Run    : 099_interrupt_chain_21h.com
[org 0x100]
jmp start

old21: dd 0
calls: db 0
msg:   db 'DOS calls counted so far: $'

my21:                            ; runs before the real DOS handler
    inc byte [cs:calls]
    jmp far [cs:old21]           ; chain to the old handler

start:
    cli
    xor ax, ax
    mov es, ax
    mov ax, [es:0x21*4]
    mov bx, [es:0x21*4+2]
    mov [old21], ax
    mov [old21+2], bx
    mov word [es:0x21*4], my21
    mov [es:0x21*4+2], cs
    sti
    mov ah, 0x09
    mov dx, msg
    int 0x21
    mov ah, 0x09
    mov dx, msg
    int 0x21
    cli
    mov ax, [old21]
    mov [es:0x21*4], ax
    mov bx, [old21+2]
    mov [es:0x21*4+2], bx
    sti
    xor ah, ah
    mov al, [calls]
    call print_num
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
