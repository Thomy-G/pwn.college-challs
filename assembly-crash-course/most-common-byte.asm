.intel_syntax noprefix
.global _start
_start:


byte_counter:

mov rbp, rsp

sub rsp, 0x200

xor rcx,rcx
dec rsi
loop:
cmp rcx, rsi
jg count
mov dl, byte ptr[rdi + rcx]
add word ptr[rsp + rdx*2], 1
inc rcx

jmp loop

count:
xor rcx, rcx
xor rdx, rdx
xor r11, r11

count_loop:
cmp rcx, 0xff
jg end

cmp word ptr[rsp+rcx*2],dx
jle 1f
mov dx, word ptr[rsp+rcx*2]
mov r11, rcx

1:
inc rcx
jmp count_loop


end:
mov rax, r11
mov rsp, rbp
ret
