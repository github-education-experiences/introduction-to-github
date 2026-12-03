; KEYWORDS: display memory filled rectangle solid block colour area
; Task   : Solid block of colour drawn in video memory
; Build  : nasm -f bin 009_video_filled_rectangle.asm -o 009_video_filled_rectangle.com
; Run    : 009_video_filled_rectangle.com
[org 0x100]
jmp start

attr:   db 0x3E                  ; yellow on cyan
width:  dw 30
height: dw 8
row:    dw 5
col:    dw 20

start:
    mov ax, 0xB800
    mov es, ax
    mov ax, [row]
    mov bx, 160
    mul bx
    mov di, ax
    mov ax, [col]
    shl ax, 1
    add di, ax
    mov cx, [height]
row_loop:
    push cx
    push di
    mov cx, [width]
    mov al, ' '
    mov ah, [attr]
col_loop:
    stosw
    loop col_loop
    pop di
    add di, 160
    pop cx
    loop row_loop
    mov ax, 0x4C00
    int 0x21
