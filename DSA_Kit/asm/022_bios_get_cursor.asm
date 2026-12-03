; KEYWORDS: get cursor position interrupt 10h read row column
; Task   : Read the cursor position, then print row and column
; Build  : nasm -f bin 022_bios_get_cursor.asm -o 022_bios_get_cursor.com
; Run    : 022_bios_get_cursor.com
[org 0x100]
jmp start

rtext: db 'Row = $'
ctext: db '  Column = $'

start:
    mov ah, 0x02                 ; first put the cursor somewhere known
    mov bh, 0
    mov dh, 9
    mov dl, 20
    int 0x10
    mov ah, 0x03                 ; now read it back: DH = row, DL = column
    mov bh, 0
    int 0x10
    push dx
    mov ah, 0x09
    mov dx, rtext
    int 0x21
    pop dx
    push dx
    mov al, dh                   ; row
    xor ah, ah
    call print_num
    mov ah, 0x09
    mov dx, ctext
    int 0x21
    pop dx
    mov al, dl                   ; column
    xor ah, ah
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
