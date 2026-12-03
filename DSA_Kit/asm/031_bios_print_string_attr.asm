; KEYWORDS: print string attribute interrupt 10h colour message
; Task   : String printed with its own colour byte
; Build  : nasm -f bin 031_bios_print_string_attr.asm -o 031_bios_print_string_attr.com
; Run    : 031_bios_print_string_attr.com
[org 0x100]
jmp start

msg: db 'COLOURED WITH ONE INTERRUPT'
len: equ $ - msg

start:
    push ds
    pop es                       ; ES:BP must point at the string, not video
    mov bp, msg
    mov cx, len
    mov dx, 0x0C20               ; row 12, column 32
    mov bx, 0x002E               ; yellow on green
    mov ax, 0x1301               ; write string and move the cursor
    int 0x10
    mov ax, 0x4C00
    int 0x21
