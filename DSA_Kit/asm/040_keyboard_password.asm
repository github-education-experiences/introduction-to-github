; KEYWORDS: password input stars echo interrupt 16h keyboard hidden
; Task   : Password typed with stars shown instead of letters
; Build  : nasm -f bin 040_keyboard_password.asm -o 040_keyboard_password.com
; Run    : 040_keyboard_password.com
[org 0x100]
jmp start

start:
    xor cx, cx                   ; CX = number of characters typed
next_key:
    mov ah, 0x00
    int 0x16
    cmp al, 13                   ; Enter ends the password
    je done
    cmp al, 8                    ; backspace?
    jne store
    cmp cx, 0
    je next_key
    dec cx                       ; remove one star from the screen
    mov ah, 0x02
    mov dl, 8
    int 0x21
    mov ah, 0x02
    mov dl, ' '
    int 0x21
    mov ah, 0x02
    mov dl, 8
    int 0x21
    jmp next_key
store:
    push ax
    inc cx
    mov ah, 0x02
    mov dl, '*'
    int 0x21
    pop ax
    jmp next_key
done:
    mov ax, 0x4C00
    int 0x21
