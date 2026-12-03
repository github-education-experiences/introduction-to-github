; KEYWORDS: keyboard read key interrupt 16h wait keypress character
; Task   : Wait for a key and print the character
; Build  : nasm -f bin 035_keyboard_read_key.asm -o 035_keyboard_read_key.com
; Run    : 035_keyboard_read_key.com
[org 0x100]
jmp start

prompt: db 'Press any key: $'

start:
    mov ah, 0x09                 ; DOS: print the prompt
    mov dx, prompt
    int 0x21
    mov ah, 0x00                 ; BIOS: wait for a key (AL = ASCII)
    int 0x16
    mov dl, al                   ; echo the key back
    mov ah, 0x02
    int 0x21
    mov ax, 0x4C00
    int 0x21
