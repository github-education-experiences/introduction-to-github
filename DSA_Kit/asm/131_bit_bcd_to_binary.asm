; KEYWORDS: bcd to binary conversion unpacked decimal
; Task   : Packed BCD turned into a plain binary number
; Build  : nasm -f bin 131_bit_bcd_to_binary.asm -o 131_bit_bcd_to_binary.com
; Run    : 131_bit_bcd_to_binary.com
[org 0x100]
jmp start

bcd:  dw 0x0027                 ; 27 in packed BCD
text: db 'Binary = $'

start:
    mov al, 0x27
    mov ah, al
    and ah, 0x0F                ; AH = the units digit
    mov dl, ah                  ; keep it, MUL is about to overwrite AH
    shr al, 4                   ; AL = the tens digit
    mov bl, 10
    mul bl                      ; AX = tens * 10
    add al, dl                  ; plus the units
    xor ah, ah
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:                       ; AX = number, prints decimal
    push ax
    push bx
    push cx
    push dx
    mov bx, 10
    xor cx, cx
divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz divide
show:
    pop dx
    add dl, '0'
    mov ah, 0x02
    int 0x21
    loop show
    pop dx
    pop cx
    pop bx
    pop ax
    ret
