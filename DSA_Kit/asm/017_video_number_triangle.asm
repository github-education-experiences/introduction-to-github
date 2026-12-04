; KEYWORDS: display memory number triangle pattern video nested loops
; Task   : Triangle of numbers, one more on each row
; Build  : nasm -f bin 017_video_number_triangle.asm -o 017_video_number_triangle.com
; Run    : 017_video_number_triangle.com
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bx, 1                    ; the number to print next
    mov cx, 1                    ; numbers in this row
    xor bp, bp                   ; row index
row_loop:
    push cx                      ; keep the row size
    mov dx, cx                   ; DX counts down inside the row
print_row:
    mov ax, bx
    call print_two_digits
    inc bx
    dec dx
    jnz print_row
    pop cx
    inc bp
    mov ax, bp                   ; DI = row * 160 (left margin)
    mov dx, 160
    mul dx
    mov di, ax
    inc cx
    cmp cx, 5
    jbe row_loop
    mov ax, 0x4C00
    int 0x21

print_two_digits:                ; AX = 0..99, prints "dd" at [ES:DI]
    xor dx, dx
    mov cx, 10
    div cx                       ; AX = tens, DX = units
    add al, '0'
    mov ah, 0x0F
    stosw
    mov al, dl
    add al, '0'
    mov ah, 0x0F
    stosw
    ret
