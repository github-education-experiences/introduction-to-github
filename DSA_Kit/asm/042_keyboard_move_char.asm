; KEYWORDS: move character arrows video memory keyboard game
; Task   : Move a character around with the arrow keys
; Build  : nasm -f bin 042_keyboard_move_char.asm -o 042_keyboard_move_char.com
; Run    : 042_keyboard_move_char.com
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    mov di, 160 * 12 + 80        ; middle of the screen
    mov al, '#'
    mov ah, 0x0F
    stosw
    sub di, 2                    ; keep DI on the character
next_key:
    mov ah, 0x00
    int 0x16
    cmp ah, 0x48                 ; up
    je go_up
    cmp ah, 0x50                 ; down
    je go_down
    cmp ah, 0x4B                 ; left
    je go_left
    cmp ah, 0x4D                 ; right
    je go_right
    cmp al, 27                   ; Escape quits
    je done
    jmp next_key
go_up:
    sub di, 160
    jmp redraw
go_down:
    add di, 160
    jmp redraw
go_left:
    sub di, 2
    jmp redraw
go_right:
    add di, 2
redraw:
    mov ax, 0xB800
    mov es, ax
    mov al, '#'
    mov ah, 0x0F
    stosw
    sub di, 2
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
