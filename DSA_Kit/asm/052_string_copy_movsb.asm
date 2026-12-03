; KEYWORDS: string copy movsb rep movs destination source
; Task   : String copied with MOVSB
; Build  : nasm -f bin 052_string_copy_movsb.asm -o 052_string_copy_movsb.com
; Run    : 052_string_copy_movsb.com
[org 0x100]
jmp start

src:  db 'COPY THIS TEXT', 0
dst:  times 20 db 0

start:
    mov ax, ds
    mov es, ax
    mov si, src                  ; DS:SI source
    mov di, dst                  ; ES:DI destination
    mov cx, 15                   ; characters to copy
    cld
    rep movsb                    ; copy CX bytes
    mov byte [di], '$'           ; make it printable
    mov ah, 0x09
    mov dx, dst
    int 0x21
    mov ax, 0x4C00
    int 0x21
