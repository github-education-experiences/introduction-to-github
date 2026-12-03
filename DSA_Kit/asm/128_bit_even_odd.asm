; KEYWORDS: even odd test lowest bit number
; Task   : TEST used to tell an even number from an odd one
; Build  : nasm -f bin 128_bit_even_odd.asm -o 128_bit_even_odd.com
; Run    : 128_bit_even_odd.com
[org 0x100]
jmp start

value: dw 0x2A
even:  db 'Even$'
odd:   db 'Odd$'

start:
    mov ax, [value]
    test ax, 1                  ; only the lowest bit matters
    jnz is_odd
    mov dx, even
    jmp show
is_odd:
    mov dx, odd
show:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
