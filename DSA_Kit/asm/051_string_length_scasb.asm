; KEYWORDS: string length scasb repne scan characters
; Task   : Length of a string found with SCASB
; Build  : nasm -f bin 051_string_length_scasb.asm -o 051_string_length_scasb.com
; Run    : 051_string_length_scasb.com
[org 0x100]
jmp start

msg:  db 'ASSEMBLY LANGUAGE', 0
text: db 'Length = $'

start:
    mov ax, ds
    mov es, ax                   ; SCASB compares ES:DI with AL
    mov di, msg
    mov cx, 0xFFFF               ; look at most this many bytes
    xor al, al                   ; we are looking for the 0 terminator
    cld
    repne scasb
    mov ax, 0xFFFF
    sub ax, cx
    dec ax                       ; AX = characters before the 0
    push ax
    mov ah, 0x09
    mov dx, text
    int 0x21
    pop ax
    call print_num
    mov ax, 0x4C00
    int 0x21

print_num:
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
