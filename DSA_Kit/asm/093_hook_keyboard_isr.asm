; KEYWORDS: hook interrupt keyboard isr int 9 handler restore ivt
; Task   : Own interrupt handler hooked on INT 9, then restored
; Build  : nasm -f bin 093_hook_keyboard_isr.asm -o 093_hook_keyboard_isr.com
; Run    : 093_hook_keyboard_isr.com
[org 0x100]
jmp start

oldtimer: dd 0
count:    db 0
text:     db 'Key presses counted, press a key$'

myisr:                           ; our own keyboard handler
    inc byte [cs:count]
    jmp far [cs:oldtimer]        ; pass the key to the old handler

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    cli                          ; interrupts off while we change the IVT
    xor ax, ax
    mov es, ax
    mov ax, [es:9*4]             ; save the old INT 9 vector
    mov bx, [es:9*4+2]
    mov [oldtimer], ax
    mov [oldtimer+2], bx
    mov word [es:9*4], myisr     ; install ours
    mov [es:9*4+2], cs
    sti
    mov ah, 0x00                 ; wait for one key
    int 0x16
    cli
    mov ax, [oldtimer]           ; put the old handler back
    mov [es:9*4], ax
    mov bx, [oldtimer+2]
    mov [es:9*4+2], bx
    sti
    mov ax, 0x4C00
    int 0x21
