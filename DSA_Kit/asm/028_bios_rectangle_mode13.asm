; KEYWORDS: rectangle graphics mode 13h filled pixels nested loops
; Task   : Filled rectangle drawn pixel by pixel
; Build  : nasm -f bin 028_bios_rectangle_mode13.asm -o 028_bios_rectangle_mode13.com
; Run    : 028_bios_rectangle_mode13.com
[org 0x100]
jmp start

left:   dw 80
top:    dw 50
width:  dw 80
height: dw 40

start:
    mov ax, 0x0013
    int 0x10
    mov word [y], 0
row_loop:
    mov ax, [y]
    cmp ax, [height]
    jae finished
    mov word [x], 0
col_loop:
    mov ax, [x]
    cmp ax, [width]
    jae next_row
    mov cx, [left]
    add cx, ax
    mov dx, [top]
    add dx, [y]
    mov ah, 0x0C
    mov al, 0x0C                 ; light red
    int 0x10
    inc word [x]
    jmp col_loop
next_row:
    inc word [y]
    jmp row_loop
finished:
    mov ah, 0x00
    int 0x16
    mov ax, 0x0003
    int 0x10
    mov ax, 0x4C00
    int 0x21

x: dw 0
y: dw 0
