; KEYWORDS: string concatenate join append copy
; Task   : Two strings joined into one buffer
; Build  : nasm -f bin 054_string_concatenate.asm -o 054_string_concatenate.com
; Run    : 054_string_concatenate.com
[org 0x100]
jmp start

first:  db 'ASSEMBLY ', 0
second: db 'LANGUAGE', 0
buffer: times 40 db 0

start:
    mov si, first
    mov di, buffer
copy_first:
    lodsb
    cmp al, 0
    je copy_second
    stosb
    jmp copy_first
copy_second:
    mov si, second
copy_loop:
    lodsb
    stosb                        ; the 0 goes across too
    cmp al, 0
    jne copy_loop
    mov byte [di - 1], '$'
    mov ah, 0x09
    mov dx, buffer
    int 0x21
    mov ax, 0x4C00
    int 0x21
