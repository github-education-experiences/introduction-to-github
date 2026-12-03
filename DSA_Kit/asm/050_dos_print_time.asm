; KEYWORDS: time dos interrupt 21h service 2c hours minutes seconds
; Task   : Current time read from DOS and printed
; Build  : nasm -f bin 050_dos_print_time.asm -o 050_dos_print_time.com
; Run    : 050_dos_print_time.com
[org 0x100]
jmp start

msg:   db 'Time: $'
colon: db ':$'

start:
    mov ah, 0x2C                 ; CH = hour, CL = minute, DH = second
    int 0x21
    push cx
    push dx
    mov ah, 0x09
    mov dx, msg
    int 0x21
    pop dx
    pop cx
    mov al, ch
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov al, cl
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, colon
    int 0x21
    mov al, dh
    xor ah, ah
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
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
