; KEYWORDS: display memory checkerboard chess pattern colours video
; Task   : Chess board pattern using two attributes
; Build  : nasm -f bin 010_video_checkerboard.asm -o 010_video_checkerboard.com
; Run    : 010_video_checkerboard.com
[org 0x100]
jmp start

light: db 0x70                   ; black on grey
dark:  db 0x07                   ; grey on black

start:
    mov ax, 0xB800
    mov es, ax
    mov cx, 25                   ; 25 rows
    xor di, di
row_loop:
    push cx
    mov cx, 80                   ; 80 columns
    mov bl, 0                    ; toggle per cell
col_loop:
    mov al, ' '
    test bl, 1
    jz use_light
    mov ah, [dark]
    jmp put
use_light:
    mov ah, [light]
put:
    stosw
    inc bl
    loop col_loop
    pop cx
    loop row_loop
    mov ax, 0x4C00
    int 0x21
