; KEYWORDS: display memory rectangle border box draw outline
; Task   : Rectangle drawn with border characters
; Build  : nasm -f bin 008_video_rectangle_border.asm -o 008_video_rectangle_border.com
; Run    : 008_video_rectangle_border.com
[org 0x100]
jmp start

attr: db 0x0F
width:  dw 40                    ; characters wide (including corners)
height: dw 10                    ; rows tall

start:
    mov ax, 0xB800
    mov es, ax
    call draw_top
    call draw_sides
    call draw_bottom
    mov ax, 0x4C00
    int 0x21

draw_top:                        ; top edge: +---+
    xor di, di
    mov al, '+'
    mov ah, [attr]
    stosw
    mov cx, [width]
    sub cx, 2
    mov al, '-'
top_loop:
    stosw
    loop top_loop
    mov al, '+'
    stosw
    ret

draw_sides:                      ; both vertical edges
    mov cx, [height]
    sub cx, 2
    mov di, 160                  ; second row, first column
side_loop:
    mov al, '|'
    mov ah, [attr]
    stosw                        ; left edge, DI = DI + 2
    mov ax, [width]
    shl ax, 1                    ; width in bytes
    sub ax, 4
    add di, ax                   ; DI now at the last column of the row
    mov al, '|'
    mov ah, [attr]
    stosw                        ; right edge, DI = start of row + width*2
    mov ax, [width]
    shl ax, 1
    neg ax
    add ax, 160                  ; jump to the start of the next row
    add di, ax
    loop side_loop
    ret

draw_bottom:                     ; bottom edge
    mov ax, [height]
    dec ax
    mov bx, 160
    mul bx
    mov di, ax
    mov al, '+'
    mov ah, [attr]
    stosw
    mov cx, [width]
    sub cx, 2
    mov al, '-'
bottom_loop:
    stosw
    loop bottom_loop
    mov al, '+'
    stosw
    ret
