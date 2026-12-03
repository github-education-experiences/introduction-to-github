; KEYWORDS: interrupt vector table ivt read address int 21h segment offset
; Task   : Address of the INT 21h handler read from the IVT
; Build  : nasm -f bin 096_ivt_read.asm -o 096_ivt_read.com
; Run    : 096_ivt_read.com
[org 0x100]
jmp start

text: db 'INT 21h vector: $'
dash: db ': $'

start:
    xor ax, ax
    mov es, ax                   ; ES = 0000, the interrupt vector table
    mov ax, [es:0x21*4]          ; offset of the INT 21h handler
    mov bx, [es:0x21*4+2]        ; segment of the handler
    push bx
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_hex
    mov ah, 0x09
    mov dx, dash
    int 0x21
    pop ax
    call print_hex
    mov ax, 0x4C00
    int 0x21

print_hex:                       ; AX printed as four hex digits
    push ax
    push bx
    push cx
    push dx
    mov bx, ax
    mov cx, 4
next_digit:
    rol bx, 4
    mov dl, bl
    and dl, 0x0F
    add dl, '0'
    cmp dl, '9'
    jbe show
    add dl, 7                    ; A..F
show:
    mov ah, 0x02
    int 0x21
    loop next_digit
    pop dx
    pop cx
    pop bx
    pop ax
    ret
