; KEYWORDS: string compare cmpsb equal different rep
; Task   : Two strings compared with CMPSB
; Build  : nasm -f bin 053_string_compare_cmpsb.asm -o 053_string_compare_cmpsb.com
; Run    : 053_string_compare_cmpsb.com
[org 0x100]
jmp start

one:  db 'HELLO', 0
two:  db 'HELLO', 0
same: db 'The strings are equal$'
diff: db 'The strings are different$'

start:
    mov ax, ds
    mov es, ax
    mov si, one
    mov di, two
    mov cx, 5
    cld
    repe cmpsb                   ; compare until a difference or CX = 0
    jne not_same
    mov dx, same
    jmp print
not_same:
    mov dx, diff
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
