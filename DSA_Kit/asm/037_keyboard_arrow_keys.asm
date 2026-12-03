; KEYWORDS: arrow keys extended scan code interrupt 16h up down left right
; Task   : Read arrow keys and say which one was pressed
; Build  : nasm -f bin 037_keyboard_arrow_keys.asm -o 037_keyboard_arrow_keys.com
; Run    : 037_keyboard_arrow_keys.com
[org 0x100]
jmp start

up:    db 'UP$'
down:  db 'DOWN$'
left:  db 'LEFT$'
right: db 'RIGHT$'
other: db 'NOT AN ARROW$'

start:
    mov ah, 0x00                 ; AH comes back as the scan code
    int 0x16
    cmp ah, 0x48
    je is_up
    cmp ah, 0x50
    je is_down
    cmp ah, 0x4B
    je is_left
    cmp ah, 0x4D
    je is_right
    mov dx, other
    jmp print
is_up:
    mov dx, up
    jmp print
is_down:
    mov dx, down
    jmp print
is_left:
    mov dx, left
    jmp print
is_right:
    mov dx, right
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
