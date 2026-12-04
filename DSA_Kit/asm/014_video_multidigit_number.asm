; KEYWORDS: display memory number multi digit divide by ten video
; Task   : Two digit number split into characters
; Build  : nasm -f bin 014_video_multidigit_number.asm -o 014_video_multidigit_number.com
; Run    : 014_video_multidigit_number.com
[org 0x100]
jmp start

number: dw 47

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov ax, [number]
    xor dx, dx
    mov bx, 10
    div bx                       ; AX = quotient, DX = remainder
    add al, '0'                  ; tens digit
    mov ah, 0x0E
    stosw
    mov al, dl
    add al, '0'                  ; units digit
    mov ah, 0x0E
    stosw
    mov ax, 0x4C00
    int 0x21
