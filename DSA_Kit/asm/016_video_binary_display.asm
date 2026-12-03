; KEYWORDS: display memory binary bits number video
; Task   : A byte printed as eight binary digits
; Build  : nasm -f bin 016_video_binary_display.asm -o 016_video_binary_display.com
; Run    : 016_video_binary_display.com
[org 0x100]
jmp start

value: db 0xA5

start:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov bl, [value]
    mov cx, 8
next_bit:
    mov al, '0'
    test bl, 0x80                ; is the top bit set?
    jz put
    mov al, '1'
put:
    mov ah, 0x0B
    stosw
    shl bl, 1                    ; move the next bit up
    loop next_bit
    mov ax, 0x4C00
    int 0x21
