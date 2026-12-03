; KEYWORDS: date dos interrupt 21h service 2a day month year
; Task   : Today's date read from DOS and printed
; Build  : nasm -f bin 049_dos_print_date.asm -o 049_dos_print_date.com
; Run    : 049_dos_print_date.com
[org 0x100]
jmp start

msg:   db 'Date: $'
slash: db '/$'

start:
    mov ah, 0x2A                 ; DOS: get date, CX = year, DH = month, DL = day
    int 0x21
    push dx                      ; keep day and month
    mov ah, 0x09
    mov dx, msg
    int 0x21
    pop dx
    push dx
    mov al, dl                   ; day
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, slash
    int 0x21
    pop dx
    mov al, dh                   ; month
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, slash
    int 0x21
    mov ax, cx                   ; year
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
