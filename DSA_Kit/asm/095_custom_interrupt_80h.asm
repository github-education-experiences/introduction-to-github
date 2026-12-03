; KEYWORDS: custom interrupt 80h install call handler iret
; Task   : Own interrupt INT 80h installed and called
; Build  : nasm -f bin 095_custom_interrupt_80h.asm -o 095_custom_interrupt_80h.com
; Run    : 095_custom_interrupt_80h.com
[org 0x100]
jmp start

old80: dd 0
msg:   db 'INT 80h handler was called$'

my80:                            ; our handler: prints and returns
    push ax
    push dx
    mov ah, 0x09
    mov dx, msg
    int 0x21
    pop dx
    pop ax
    iret

start:
    cli
    xor ax, ax
    mov es, ax
    mov ax, [es:0x80*4]
    mov bx, [es:0x80*4+2]
    mov [old80], ax
    mov [old80+2], bx
    mov word [es:0x80*4], my80
    mov [es:0x80*4+2], cs
    sti
    int 0x80                     ; call it
    cli
    mov ax, [old80]              ; restore the old vector
    mov [es:0x80*4], ax
    mov bx, [old80+2]
    mov [es:0x80*4+2], bx
    sti
    mov ax, 0x4C00
    int 0x21
