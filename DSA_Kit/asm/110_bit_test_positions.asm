; KEYWORDS: test bit positions and check jz bit string
; Task   : TEST every bit of a byte and print it as bits
; Build  : nasm -f bin 110_bit_test_positions.asm -o 110_bit_test_positions.com
; Run    : 110_bit_test_positions.com
[org 0x100]
jmp start

value: dw 0x00A5
mask:  dw 0x0080
text:  db 'Bits = $'

start:
    mov ah, 0x09
    mov dx, text
    int 0x21
    mov cx, 8
next_bit:
    mov ax, [value]
    test ax, [mask]              ; does not change AX or the mask
    jz is_zero
    mov dl, '1'
    jmp show_bit
is_zero:
    mov dl, '0'
show_bit:
    mov ah, 0x02
    int 0x21
    shr word [mask], 1
    loop next_bit
    mov ax, 0x4C00
    int 0x21
