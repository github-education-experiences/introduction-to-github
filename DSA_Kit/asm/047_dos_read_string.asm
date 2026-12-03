; KEYWORDS: read string dos interrupt 21h service 0a input line
; Task   : Read a line of text with DOS service 0Ah, then print it
; Build  : nasm -f bin 047_dos_read_string.asm -o 047_dos_read_string.com
; Run    : 047_dos_read_string.com
[org 0x100]
jmp start

prompt: db 'Type your name: $'
buffer: db 30                   ; maximum characters
        db 0                    ; characters actually typed
        times 32 db 0           ; the text itself

start:
    mov ah, 0x09
    mov dx, prompt
    int 0x21
    mov ah, 0x0A                 ; DOS: read a line into the buffer
    mov dx, buffer
    int 0x21
    mov ah, 0x09
    mov dx, crlf
    int 0x21
    mov bl, [buffer + 1]         ; BL = how many characters came in
    xor bh, bh
    mov byte [buffer + 2 + bx], '$'   ; terminate it for service 09h
    mov dx, buffer + 2
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21

crlf: db 13, 10, '$'
