; KEYWORDS: parity even odd count bits jp
; Task   : Parity of a byte worked out from its one bits
; Build  : nasm -f bin 127_bit_parity.asm -o 127_bit_parity.com
; Run    : 127_bit_parity.com
[org 0x100]
jmp start

value: dw 0x00B7
even:  db 'Even parity$'
odd:   db 'Odd parity$'

start:
    mov ax, [value]
    xor cx, cx
    mov dx, 16
count:
    shr ax, 1
    adc cx, 0
    dec dx
    jnz count
    test cx, 1                  ; odd number of ones means odd parity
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
