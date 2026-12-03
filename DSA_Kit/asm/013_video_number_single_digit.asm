; KEYWORDS: display memory number digit video single
; Task   : One digit (5) shown on the screen
; Build  : nasm -f bin 013_video_number_single_digit.asm -o 013_video_number_single_digit.com
; Run    : 013_video_number_single_digit.com
[org 0x100]
jmp start

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov al, '5'                  ; digit = number + '0'
    mov ah, 0x0F
    stosw
    mov al, '0'                  ; the digit below it, for comparison
    mov ah, 0x07
    stosw
    mov ax, 0x4C00
    int 0x21
