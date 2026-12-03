; KEYWORDS: display memory centered name middle screen video
; Task   : Name printed in the middle of the screen
; Build  : nasm -f bin 002_video_centered_name.asm -o 002_video_centered_name.com
; Run    : 002_video_centered_name.com
[org 0x100]
jmp start

name: db 'ASMAD NADEEM', 0
row:  dw 12                      ; middle row of a 25 row screen
col:  dw 34                      ; roughly the middle column

start:
    mov ax, 0xB800
    mov es, ax
    mov ax, [row]                ; DI = row * 160 + col * 2
    mov bx, 160
    mul bx
    mov di, ax
    mov ax, [col]
    shl ax, 1
    add di, ax

    mov si, name
    mov ah, 0x0E                 ; yellow on black
next_char:
    lodsb
    cmp al, 0
    je done
    stosw
    jmp next_char
done:
    mov ax, 0x4C00
    int 0x21
