; KEYWORDS: print string interrupt 10h bios write string teletype
; Task   : Whole string printed with INT 10h service 13h
; Build  : nasm -f bin 019_bios_print_string.asm -o 019_bios_print_string.com
; Run    : 019_bios_print_string.com
[org 0x100]
jmp start

msg: db 'PRINTED WITH INT 10h, SERVICE 13h'
len: equ $ - msg

start:
    push ds
    pop es                       ; ES = DS, so ES:BP points at the string
    mov bp, msg                  ; BP = offset of the text
    mov cx, len                  ; CX = number of characters
    mov dx, 0x0A20               ; DH = row 10, DL = column 32
    mov bx, 0x001F               ; BH = page 0, BL = white on blue
    mov ax, 0x1300               ; write string, cursor not moved
    int 0x10
    mov ax, 0x4C00
    int 0x21
