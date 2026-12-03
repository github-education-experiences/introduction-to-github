; KEYWORDS: echo keys until escape interrupt 16h loop keyboard
; Task   : Every typed key is echoed until Escape
; Build  : nasm -f bin 038_keyboard_echo_until_esc.asm -o 038_keyboard_echo_until_esc.com
; Run    : 038_keyboard_echo_until_esc.com
[org 0x100]
jmp start


start:
next_key:
    mov ah, 0x00                 ; wait for a key
    int 0x16
    cmp al, 27                   ; Escape?
    je done
    mov dl, al
    mov ah, 0x02                 ; print it
    int 0x21
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
