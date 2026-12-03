; KEYWORDS: balanced parentheses brackets stack check string
; Task   : Brackets checked with a stack
; Build  : nasm -f bin 092_stack_balanced_parentheses.asm -o 092_stack_balanced_parentheses.com
; Run    : 092_stack_balanced_parentheses.com
[org 0x100]
jmp start

msg:  db '((A+B)*(C-D))', 0
ok:   db 'Balanced$'
bad:  db 'Not balanced$'
depth: dw 0

start:
    mov si, msg
next_char:
    lodsb
    cmp al, 0
    je check_end
    cmp al, '('
    jne maybe_close
    inc word [depth]              ; push
    jmp next_char
maybe_close:
    cmp al, ')'
    jne next_char
    cmp word [depth], 0
    je fail
    dec word [depth]              ; pop
    jmp next_char
check_end:
    cmp word [depth], 0
    jne fail
    mov dx, ok
    jmp print
fail:
    mov dx, bad
print:
    mov ah, 0x09
    int 0x21
    mov ax, 0x4C00
    int 0x21
