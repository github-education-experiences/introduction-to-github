; KEYWORDS: int 3 breakpoint software interrupt debug trap
; Task   : INT 3 breakpoint and a software interrupt chain
; Build  : nasm -f bin 097_int3_breakpoint.asm -o 097_int3_breakpoint.com
; Run    : 097_int3_breakpoint.com
[org 0x100]
jmp start

msg: db 'Before the breakpoint', 13, 10, '$'
after: db 'After the breakpoint', 13, 10, '$'

start:
    mov ah, 0x09
    mov dx, msg
    int 0x21
    int 3                        ; breakpoint: debugger stops here
    mov ah, 0x09
    mov dx, after
    int 0x21
    mov ax, 0x4C00
    int 0x21
