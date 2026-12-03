; KEYWORDS: timer interrupt 1ch tick count handler hook bios
; Task   : Timer tick handler hooked on INT 1Ch
; Build  : nasm -f bin 094_timer_interrupt_1c.asm -o 094_timer_interrupt_1c.com
; Run    : 094_timer_interrupt_1c.com
[org 0x100]
jmp start

oldtimer: dd 0
ticks:    db 0
msg:      db 'Waiting about one second...', 13, 10, '$'

mytimer:                         ; runs on every timer tick (18.2 per second)
    inc byte [cs:ticks]
    jmp far [cs:oldtimer]

start:
    mov ah, 0x09
    mov dx, msg
    int 0x21
    cli
    xor ax, ax
    mov es, ax
    mov ax, [es:0x1C*4]
    mov bx, [es:0x1C*4+2]
    mov [oldtimer], ax
    mov [oldtimer+2], bx
    mov word [es:0x1C*4], mytimer
    mov [es:0x1C*4+2], cs
    sti
tick_wait:
    cmp byte [ticks], 18         ; about one second
    jb tick_wait
    cli
    mov ax, [oldtimer]
    mov [es:0x1C*4], ax
    mov bx, [oldtimer+2]
    mov [es:0x1C*4+2], bx
    sti
    mov ax, 0x4C00
    int 0x21
